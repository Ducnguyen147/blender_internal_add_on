# Fixed Texture Brush Size: complete guide

[Back to the overview](../README.md)

In Texture Paint, Blender measures the brush in screen pixels. When you zoom in, the same brush paints a thinner line on the model. This add-on keeps the brush equally wide **on the model**, so your lines match at every zoom level.

![Two lines painted at two zoom levels, without and with the add-on](images/brush_compare.png)

Both pictures show two lines. The upper one was painted from far away, the lower one after zooming in.

**Contents**

1. [Prepare a model for painting](#1-prepare-a-model-for-painting)
2. [Paint with a fixed brush size](#2-paint-with-a-fixed-brush-size)
3. [Change the brush size](#3-change-the-brush-size)
4. [Switch it on and off](#4-switch-it-on-and-off)
5. [What each setting means](#5-what-each-setting-means)
6. [Problems and fixes](#6-problems-and-fixes)

## 1. Prepare a model for painting

Skip this part if you can already paint on your model.

1. Click the model to select it.
2. Open the mode menu at the top left of the 3D view (it says **Object Mode**) and choose **Texture Paint**.
3. If the model turns pink, it has no picture to paint on yet. Click **Texture Slots** at the top of the 3D view, press **+** and choose **Base Color**.

   ![The Texture Slots menu with the plus button and Base Color](images/brush_texture_slot.png)

4. In the window that opens, press **Add**. For thin lines, first set Width and Height to 4096.

The model also needs a UV map, which tells Blender where each part of the picture goes on the model. Blender's own basic shapes have one. For your own model, select it, switch to **Edit Mode**, press **A** to select everything, and choose **UV > Smart UV Project**.

> **Save your painting.** The painted picture is not saved together with the .blend file. After painting, open an **Image Editor**, choose your picture there and use **Image > Save**.

## 2. Paint with a fixed brush size

1. Switch to **Texture Paint** mode.
2. Move the mouse over the model. The add-on now remembers how wide the brush is on the surface.
3. Paint.
4. Zoom in or out with the mouse wheel. The brush circle grows and shrinks on the screen, but it always covers the same area of the model.

## 3. Change the brush size

1. Keep the mouse over the model and press **F**.
2. Move the mouse until the circle has the right size.
3. Click to accept, or right-click to cancel.

The new size is now the fixed one. You can also type a number into **Width on Surface** in the panel. This is useful when you want the same line width on another day.

## 4. Switch it on and off

There are two places:

- In the bar above the 3D view, press **Fixed Size**. Blue means on. If you can't see the button, put the mouse on that bar and turn the mouse wheel to scroll it.

  ![The Fixed Size button at the right end of the bar](images/brush_header.png)

- In the side panel (**N**), open the **Tool** tab and scroll down to **Fixed Brush Size**.

When you switch it on again, it keeps the size that the brush has at that moment.

## 5. What each setting means

![The Fixed Brush Size panel](images/brush_panel.png)

| Setting | Meaning |
| --- | --- |
| **Same Size When Zooming** | Switches the add-on on or off |
| **Width on Surface** | Brush width on the model. The line below shows it in millimetres |
| **On screen now** | Size of the brush circle on your screen right now, in pixels |
| **Lock Current Size** | Makes the brush size you see now the fixed one |

## 6. Problems and fixes

**The brush still changes when I zoom.**

1. Check that **Same Size When Zooming** is ticked, and that the mouse is over the model.
2. Version 1.0.0 does this in every file that was newly made in Blender 5.3. To fix it, open **Brush Settings** in the **Tool** tab and click the first small icon next to **Size**, so that it is no longer blue. Every brush has its own icon.

   ![The Size row in Brush Settings, with the blue icon next to it](images/brush_shared_size.png)

**I can't find the panel.** It only shows in Texture Paint mode, at the bottom of the **Tool** tab.

**The size jumps at the edge of the model.** The add-on measures the point under the mouse. Beside the model there is nothing to measure, so the last size stays until the mouse is over the model again.

**The line looks blurry or has steps.** The picture is too small for thin lines. Use a 4096 picture for new models.

**Does it work for sculpting?** No. It only changes the brush in Texture Paint mode.
