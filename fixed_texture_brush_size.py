bl_info = {
    "name": "Fixed Texture Brush Size",
    "author": "Claude",
    "version": (1, 0, 0),
    "blender": (4, 2, 0),
    "location": "3D Viewport > Texture Paint > Sidebar (N) > Tool > Fixed Brush Size",
    "description": "Keeps the Texture Paint brush the same size on the surface while you zoom in and out",
    "category": "Paint",
}

# How it works: Blender's texture brush is measured in screen pixels. This add-on remembers the
# brush width *on the surface* (in scene units). Whenever the view or the cursor moves, it ray-casts
# the painted object under the cursor, measures how many screen pixels one scene unit covers there,
# and sets the brush's pixel size to match. Resizing with F (or typing a size) updates the width
# on the surface, so the new size is the one that stays fixed.

import bpy
from bpy.app.handlers import persistent
from bpy.props import BoolProperty, FloatProperty
from mathutils import Vector
from bpy_extras import view3d_utils

TIMER_INTERVAL = 0.05  # seconds between zoom checks

_state = {
    "mouse": None,       # last cursor position over a 3D View (window coordinates)
    "window_ptr": None,  # window that cursor was in
    "last_set": None,    # brush pixel size we last saw/wrote, to spot resizes made by the user
    "ppu": None,         # screen pixels per scene unit at the last sample
    "sig": None,         # inputs of the last update, to skip work when nothing changed
}
_keymaps = []


def _prefs():
    addon = bpy.context.preferences.addons.get(__name__)
    return addon.preferences if addon else None


def _size_owner(scene):
    ip = scene.tool_settings.image_paint
    ups = ip.unified_paint_settings
    if ip.brush is None or ups.use_unified_size:
        return ups
    return ip.brush


def _find_window(wm):
    ptr = _state["window_ptr"]
    for win in wm.windows:
        if ptr is None or win.as_pointer() == ptr:
            return win
    return None


def _region_under(window, x, y):
    screen = window.screen
    if screen is None:
        return None, None
    for area in screen.areas:
        if area.type != 'VIEW_3D':
            continue
        if not (area.x <= x < area.x + area.width and area.y <= y < area.y + area.height):
            continue
        for region in area.regions:
            if (region.type == 'WINDOW'
                    and region.x <= x < region.x + region.width
                    and region.y <= y < region.y + region.height):
                return area, region
    return None, None


def _pixels_per_unit(window, obj, area, region, rv3d, x, y):
    """Screen pixels per scene unit on the surface under the cursor, or None when off the object."""
    coord = (x - region.x, y - region.y)
    with bpy.context.temp_override(window=window, area=area, region=region):
        depsgraph = bpy.context.evaluated_depsgraph_get()
    origin = view3d_utils.region_2d_to_origin_3d(region, rv3d, coord)
    direction = view3d_utils.region_2d_to_vector_3d(region, rv3d, coord)
    mw = obj.matrix_world
    mwi = mw.inverted_safe()
    hit, loc, _nor, _idx = obj.ray_cast(
        mwi @ origin, (mwi.to_3x3() @ direction).normalized(), depsgraph=depsgraph)
    if not hit:
        return None
    point = mw @ loc
    a = view3d_utils.location_3d_to_region_2d(region, rv3d, point)
    if a is None:
        return None
    eps = max(rv3d.view_distance * 0.01, 1e-6)
    right = rv3d.view_rotation @ Vector((1.0, 0.0, 0.0))
    b = view3d_utils.location_3d_to_region_2d(region, rv3d, point + right * eps)
    if b is None:
        return None
    px = (b - a).length
    return px / eps if px > 1e-9 else None


def _update(force=False):
    prefs = _prefs()
    if prefs is None or not prefs.enabled or _state["mouse"] is None:
        return
    window = _find_window(bpy.context.window_manager)
    if window is None:
        return
    obj = window.view_layer.objects.active
    if obj is None or obj.type != 'MESH' or obj.mode != 'TEXTURE_PAINT':
        return
    x, y = _state["mouse"]
    area, region = _region_under(window, x, y)
    if area is None:
        return
    rv3d = region.data
    if rv3d is None:
        return
    scene = window.scene
    owner = _size_owner(scene)
    cur = owner.size

    # The size changed and we didn't do it: the user resized the brush (F, typed a value,
    # switched brush). That new size becomes the fixed width on the surface.
    if _state["last_set"] is not None and cur != _state["last_set"] and _state["ppu"]:
        scene.fixed_brush_world_size = cur / _state["ppu"]
    _state["last_set"] = cur

    world = scene.fixed_brush_world_size
    view_sig = tuple(v for row in rv3d.perspective_matrix for v in row)
    sig = (x, y, region.width, region.height, obj.name, cur, round(world, 10), view_sig)
    if not force and sig == _state["sig"]:
        return
    _state["sig"] = sig

    ppu = _pixels_per_unit(window, obj, area, region, rv3d, x, y)
    if ppu is None:
        return  # cursor isn't over the object: keep the current size
    _state["ppu"] = ppu
    if world <= 0.0:
        world = cur / ppu  # first use: lock the current size at the current zoom
        scene.fixed_brush_world_size = world
    want = world * ppu
    # Small tolerance so the size doesn't flicker by a pixel as the cursor moves across the face.
    if abs(want - cur) >= max(1.0, 0.08 * want):
        new = max(1, min(10000, int(round(want))))
        if new != cur:
            owner.size = new
            _state["last_set"] = new


def _tick():
    try:
        _update()
    except Exception as exc:  # never let the timer die
        print("[Fixed Brush Size]", exc)
    return TIMER_INTERVAL


class PAINT_OT_fixed_brush_size_track(bpy.types.Operator):
    """Remember where the cursor is over the 3D View (runs on mouse move and passes the event on)"""
    bl_idname = "paint.fixed_brush_size_track"
    bl_label = "Fixed Brush Size: Track Cursor"
    bl_options = {'INTERNAL'}

    @classmethod
    def poll(cls, context):
        return (context.area is not None and context.area.type == 'VIEW_3D'
                and context.region is not None and context.region.type == 'WINDOW')

    def invoke(self, context, event):
        _state["mouse"] = (event.mouse_x, event.mouse_y)
        _state["window_ptr"] = context.window.as_pointer()
        try:
            _update()
        except Exception as exc:
            print("[Fixed Brush Size]", exc)
        return {'PASS_THROUGH'}


class PAINT_OT_fixed_brush_size_capture(bpy.types.Operator):
    """Make the brush's current on-screen size its fixed width on the surface"""
    bl_idname = "paint.fixed_brush_size_capture"
    bl_label = "Lock Current Size"
    bl_options = {'INTERNAL'}

    def execute(self, context):
        scene = context.scene
        owner = _size_owner(scene)
        scene.fixed_brush_world_size = (owner.size / _state["ppu"]) if _state["ppu"] else 0.0
        _state["sig"] = None
        return {'FINISHED'}


def _on_enabled_changed(self, context):
    # Turning it on locks whatever size the brush has right now.
    if self.enabled and context.scene is not None:
        context.scene.fixed_brush_world_size = 0.0
    _state.update(sig=None, last_set=None)


class FixedBrushSizePreferences(bpy.types.AddonPreferences):
    bl_idname = __name__

    enabled: BoolProperty(
        name="Same Size When Zooming",
        description="Keep the Texture Paint brush the same size on the surface when you zoom in or out",
        default=True,
        update=_on_enabled_changed,
    )

    def draw(self, context):
        self.layout.prop(self, "enabled")


class VIEW3D_PT_fixed_brush_size(bpy.types.Panel):
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Tool"
    bl_label = "Fixed Brush Size"

    @classmethod
    def poll(cls, context):
        return context.mode == 'PAINT_TEXTURE'

    def draw(self, context):
        layout = self.layout
        prefs = _prefs()
        scene = context.scene
        layout.prop(prefs, "enabled")
        col = layout.column(align=True)
        col.active = prefs.enabled
        col.prop(scene, "fixed_brush_world_size", text="Width on Surface")
        w = scene.fixed_brush_world_size
        if w > 0:
            mm = w * scene.unit_settings.scale_length * 1000.0
            col.label(text=f"= {mm:.2f} mm")
        else:
            col.label(text="Hover over the model to lock the current size")
        col.label(text=f"On screen now: {_size_owner(scene).size} px")
        layout.operator(PAINT_OT_fixed_brush_size_capture.bl_idname, icon='LOCKED')
        layout.label(text="Press F to resize; the new size stays fixed", icon='INFO')


def _draw_tool_header(self, context):
    if context.mode != 'PAINT_TEXTURE':
        return
    prefs = _prefs()
    if prefs is not None:
        self.layout.prop(prefs, "enabled", text="Fixed Size",
                         icon='LOCKED' if prefs.enabled else 'UNLOCKED')


def _on_world_size_changed(self, context):
    _state["sig"] = None


@persistent
def _on_load_post(*_args):
    _state.update(mouse=None, window_ptr=None, last_set=None, ppu=None, sig=None)


classes = (
    FixedBrushSizePreferences,
    PAINT_OT_fixed_brush_size_track,
    PAINT_OT_fixed_brush_size_capture,
    VIEW3D_PT_fixed_brush_size,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.fixed_brush_world_size = FloatProperty(
        name="Width on Surface",
        description="Brush width on the painted surface. It stays the same at any zoom; "
                    "press F over the model to change it",
        default=0.0, min=0.0, soft_max=0.05, precision=5,
        subtype='DISTANCE', unit='LENGTH',
        update=_on_world_size_changed,
    )
    bpy.types.VIEW3D_HT_tool_header.append(_draw_tool_header)

    kc = bpy.context.window_manager.keyconfigs.addon
    if kc is not None:
        km = kc.keymaps.new(name="Image Paint", space_type='EMPTY', region_type='WINDOW')
        kmi = km.keymap_items.new(PAINT_OT_fixed_brush_size_track.bl_idname, 'MOUSEMOVE', 'ANY', any=True)
        _keymaps.append((km, kmi))

    if not bpy.app.timers.is_registered(_tick):
        bpy.app.timers.register(_tick, first_interval=0.5, persistent=True)
    if _on_load_post not in bpy.app.handlers.load_post:
        bpy.app.handlers.load_post.append(_on_load_post)


def unregister():
    if bpy.app.timers.is_registered(_tick):
        bpy.app.timers.unregister(_tick)
    if _on_load_post in bpy.app.handlers.load_post:
        bpy.app.handlers.load_post.remove(_on_load_post)
    for km, kmi in _keymaps:
        try:
            km.keymap_items.remove(kmi)
        except Exception:
            pass
    _keymaps.clear()
    try:
        bpy.types.VIEW3D_HT_tool_header.remove(_draw_tool_header)
    except Exception:
        pass
    del bpy.types.Scene.fixed_brush_world_size
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
