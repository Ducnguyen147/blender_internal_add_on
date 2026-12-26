# Blender add-ons

Two add-ons for building and animating characters in Blender.

| Add-on | File | What it does | Guide |
| --- | --- | --- | --- |
| **Marrow Rig** 1.1.0 | `marrow_rig-1.1.0.zip` | Gives any human character a skeleton with handles: body, hands, face and hair. You click where the joints are, or let it find them. | [Read the guide](docs/marrow_rig.md) |
| **Fixed Texture Brush Size** 1.0.0 | `fixed_texture_brush_size.py` | Keeps the Texture Paint brush equally wide on the model while you zoom in and out. | [Read the guide](docs/fixed_texture_brush_size.md) |

**Blender version:** Marrow Rig works in Blender 4.2 and newer. Fixed Texture Brush Size needs Blender 5 and was tested in 5.3.

## Install an add-on

Both files are installed the same way. Do not unzip the zip file.

1. In Blender, open **Edit > Preferences**.
2. Click **Add-ons** on the left.
3. Click the small arrow at the top right, then **Install from Disk...**

   ![The Preferences window with Add-ons, the arrow and Install from Disk marked](docs/images/install_from_disk.png)

4. Choose the file from this folder and press **Install from Disk**.
5. The add-on appears in the list. A tick in its box means it is switched on.
6. Repeat steps 3 and 4 for the other file, then close the window.

![Both add-ons in the list, switched on](docs/images/installed.png)

## Find the add-ons

Move the mouse over the 3D view and press **N**. The side panel opens on the right.

- **Marrow Rig** has its own tab, called **Marrow**.
- **Fixed Texture Brush Size** is at the bottom of the **Tool** tab. It only shows in Texture Paint mode.

## Update an add-on

1. Install the new file in the same way. It replaces the old version.
2. For `fixed_texture_brush_size.py`, also untick its box in the list and tick it again. Blender loads the new file only then.

Characters that already have a Marrow rig keep working.

## Switch off or remove an add-on

- **Switch off:** untick its box in **Preferences > Add-ons**.
- **Remove Fixed Texture Brush Size:** in the same list, open its entry with the arrow on the left and press **Uninstall**.
- **Remove Marrow Rig:** go to **Preferences > Get Extensions**. Under **Installed**, click the arrow on the right of Marrow Rig and choose **Uninstall**. Rigged characters still work without it.
