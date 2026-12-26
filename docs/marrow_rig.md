# Marrow Rig: complete guide

[Back to the overview](../README.md)

Marrow Rig puts a skeleton with handles into a human character, so that you can pose and animate it. It covers the body, hands, face and hair, and it is made for any human character, not just for one model.

![A posed character with its coloured handles](images/marrow_pose.png)

The way from a finished model to an animation:

**1 Joints** → **2 Movable Hair** → **3 Build** → **4 Connect Meshes** → **Animate**

**Contents**

- [Words used in this guide](#words-used-in-this-guide)
- [Before you start](#before-you-start)
- [Open the panel](#open-the-panel)
- [Step 1: Joints](#step-1-joints)
- [Step 2: Movable hair](#step-2-movable-hair)
- [Step 3: Build the rig](#step-3-build-the-rig)
- [Step 4: Connect the meshes](#step-4-connect-the-meshes)
- [Pose the character](#pose-the-character)
- [Make an animation](#make-an-animation)
- [Arms and legs: FK and IK](#arms-and-legs-fk-and-ik)
- [Hands](#hands)
- [Face and singing](#face-and-singing)
- [Hair motion](#hair-motion)
- [Change something later](#change-something-later)
- [Problems and fixes](#problems-and-fixes)

## Words used in this guide

| Word | Meaning |
| --- | --- |
| **Mesh** | One object of your model, such as the shirt or the hair |
| **Joint** | A place where the body bends, such as the elbow |
| **Guide** | A simple skeleton that marks the joints. Marrow builds the rig from it |
| **Rig** | The finished skeleton with its controls |
| **Control** | A coloured ring or shape around the character. You move the controls, and the character follows |
| **Lock** or **strand** | A piece of hair, or another hanging part such as a tie or a skirt |
| **Key** | A pose saved on one frame. Blender fills in the movement between two keys |

## Before you start

- Your character is a human with arms and legs. It can be one mesh or many parts.
- Most starting poses work: arms out, arms down, a step, sitting.
- The character looks at you when you choose **View > Viewpoint > Front**. If it looks another way, change **Facing** in the panel.
- Mirror, Subdivision and outline modifiers can stay. You don't need to apply them.
- For a mouth that opens, the mesh needs a cut between the lips. For eyes that close, it needs eyelids.
- Save a copy of your file first (**File > Save As**).

## Open the panel

1. Switch to **Object Mode** (menu at the top left of the 3D view).
2. Put the mouse over the 3D view and press **N**. The side panel opens on the right.
3. Click the **Marrow** tab.

![The Marrow tab with the Click the Points button](images/marrow_start.png)

**Which meshes are used?** With nothing selected, Marrow uses everything you can see. With one part selected, it uses the whole character that this part belongs to. To choose the parts yourself, select several of them: hold **Shift** and click each one.

## Step 1: Joints

You can click the joints yourself (**By Hand**) or let Marrow find them (**Automatic**). You can also mix both: start automatically, then correct single points by hand.

### By Hand

1. Under **1 Joints**, keep **By Hand** on.
2. Press **Click the Points**. The view turns to the front, and a box tells you which point to click.
3. Click that place on the character. The white ring shows where Marrow would put it. If the ring is already right, press **Enter** instead.
4. Continue until all points are placed. Left and right are placed together, so one side is enough.

![Clicking the shoulder: the white rings show the suggested place](images/marrow_click_joint.png)

Marrow asks for these points:

| Point | Where to click |
| --- | --- |
| Chin | The lowest point of the face, at the front |
| Neck | The bottom of the neck, where it comes out of the body |
| Shoulder | Where the arm turns, just below the top of the shoulder |
| Elbow | The middle of the elbow |
| Wrist | Where the arm ends and the hand begins |
| Middle finger tip | The end of the longest finger |
| Hip joint | The top of the leg, in the crease between belly and thigh |
| Knee | The middle of the knee |
| Ankle | The middle of the ankle, above the heel |
| Eye | The middle of the pupil |
| Nose | The tip of the nose |

If your model shows no clear eyelids, brows or mouth, Marrow asks for those too. Everything else, such as the spine and the finger joints, is worked out from your clicks.

For face points, the view zooms in and the hair is hidden for a moment.

![Clicking the eye](images/marrow_click_eye.png)

**Keys while you click**

| Key | What it does |
| --- | --- |
| Left mouse button | Places the point. Hold and drag to fine-tune it |
| Enter or Space | The ring is right, go on |
| Backspace or Ctrl+Z | One point back |
| Esc | Stop here and keep what you placed |
| 1, 3, 7 (the number keys above the letters) | Look from the front, the side or the top |
| H | Hide or show the hair |
| Middle mouse button, mouse wheel | Turn and zoom the view as usual |

The panel has buttons for all of this as well. A point always lands in the middle of the arm or leg under the mouse, so you only aim from one direction.

**Settings**

- **Ask For:** *Main Points* asks for the points in the table. *Every Point* asks for all joints, including spine, fingers, feet, eyelids and brows.
- **Both Sides Together:** turn it off for a pose in which left and right differ.
- **Turn the View for Me:** turn it off if you want to move the view yourself.

### Correct one point

After the round, the panel lists all points in five groups: Body, Arms, Hands, Legs and Face. Click a group to open it.

![Left: the list of points. Right: the list of parts](images/marrow_points_and_parts.png)

- **Check mark:** you placed it. **Dot:** Marrow found it on the model. **Question mark:** a guess, so better check it.
- Press the name of a point, then click its new place on the character.
- Press **X** next to a point to let Marrow find it again.

### Automatic

1. Under **1 Joints**, choose **Automatic**.
2. Press **Fit Guide to Character**.
3. Turn the view and check the joints. Correct wrong ones as described above.

Arms or hands that rest on the head, the lap or the body are often read wrongly. Click those points yourself.

### Fine-tune in Edit Mode

1. Press **Adjust in Edit Mode**. The guide appears as coloured bones: red is right, blue is left, yellow is the middle.
2. Click the round end of a bone and press **G** to move it. Click to accept.
3. Press **Done Adjusting**.

![The guide in Edit Mode](images/marrow_edit_mode.png)

- **Left to Right** and **Right to Left** copy the joints of one side to the other.
- **Body**, **Hands**, **Face** and **Hair** show or hide parts of the guide.

**From a selection:** you can also use your model's own edge loops. Select a mesh, press **Tab** for Edit Mode and select the loop around a joint: hold **Alt** and click an edge. Then open the group in the panel and press the small icon to the right of the point. The point moves to the middle of your selection.

### Parts: tell Marrow what each object is

Marrow reads the names of your objects to know what is hair, eye or clothes. Open **Parts** at the top of step 1 to check this. If something is wrong, choose the right part from the menu next to it. **Selected Objects Are** sets the part for several objects at once.

| Part | Use it for |
| --- | --- |
| Body / Clothes | Skin, clothes, shoes |
| Face / Head | A head that is an object of its own |
| Hair / Strands | Hair |
| Eyebrows, Eyelids / Lashes, Eyeball / Eye White, Iris / Pupil | Parts of the eyes |
| Upper Teeth, Lower Teeth, Tongue | Inside of the mouth |
| On Head (rigid) | Glasses, hats, horns |
| On One Bone (rigid) | Hard things that stick to one bone, such as a watch |
| Leave Alone | Objects that should not be connected |

## Step 2: Movable hair

Here you choose which hair swings. Hair you don't choose stays fixed to the head. You can skip this step.

### Click along a lock

1. Under **2 Movable Hair**, keep **By Hand** on and press **Click Along a Lock**.
2. Click the root of a lock, where it should start to move.
3. Click along the lock to its tip. Two to five clicks are enough. Orange shows what will move.
4. Press the **Up** or **Down** arrow key to make the orange part wider or narrower.
5. Press **Enter**. The lock is done.
6. Continue with the next lock, or press **Esc** to finish.

![One lock, clicked from root to tip](images/marrow_lock_one.png)

![Three locks done](images/marrow_locks_done.png)

This also works on clothes, for example along a tie or down a skirt. Hair made of curves works too: when you connect it in step 4, Marrow makes a mesh copy and hides the curves.

### Make a selection movable

Use this when you want to choose the exact points.

1. Select the hair object and press **Tab** for Edit Mode.
2. Select the points or faces of one lock.
3. Press **Make Selection Movable**.

![A selected lock in Edit Mode](images/marrow_select_lock.png)

### Automatic

1. Select the hair object.
2. Under **2 Movable Hair**, choose **Automatic** and press **Find Hair Strands**. **Max** is the largest number of strands it makes.

**Strand at 3D Cursor** adds a single strand at Blender's 3D cursor (the red and white circle). You then bring it into shape with **Adjust in Edit Mode**.

### Correct a lock

Every lock is in the list below the buttons.

- **Brush icon:** paint what moves. Red moves, black and blue stay. Hold **Ctrl** while painting to take away. Press **Done Painting** when you are finished.
- **X:** removes the lock. Its hair stays on the head again. **Remove All Strands** clears the whole list.

![Painting what moves with a lock](images/marrow_paint_lock.png)

### Settings

- **Bones per Strand:** more bones bend softer, fewer are quicker to animate. Three is a good start.
- **Same on the Other Side:** also makes the lock on the opposite side movable.
- **Hangs On:** the bone the lock hangs on. Leave it empty for hair. For a tie choose `chest`, for a skirt `hips`.

## Step 3: Build the rig

Press **Build Rig**. The coloured controls appear around the character.

| Setting | Meaning |
| --- | --- |
| **Eyes** | *Drawn* moves only the iris over the face, best for anime and flat eyes. *Round* turns the whole eyeball |
| **Arms** | How the arms start: *FK* or *IK*. You can switch at any time, see [FK and IK](#arms-and-legs-fk-and-ik) |
| **Twist** | Bones per arm and leg part. More gives smoother twisting |
| **Size** | Size of the controls |

## Step 4: Connect the meshes

Press **Connect Meshes**. From now on the character follows the rig.

![Steps 3 and 4 in the panel](images/marrow_build_connect.png)

- Connect skin and clothes together. Skin under clothes then moves with the clothes and does not come through.
- **Softness** changes how gradually the skin bends from one bone to the next.
- **Preserve Volume** keeps joints fuller when they bend a lot.
- **Disconnect** removes the connection of the selected meshes.
- **Shape Keys** gives shape keys that you made yourself a slider in the Face panel.

## Pose the character

1. Scroll down in the panel to **Animate** and press **Pose the Rig**.
2. Click a control. Its name appears at the top left of the 3D view.
3. Press **R** to rotate it or **G** to move it, move the mouse, then click to accept. Right-click cancels.
4. **Reset Pose** brings everything back. **Reset Selected** only resets the selected controls.

![The controls of the body](images/marrow_controls_body.png)

| Control | What it does |
| --- | --- |
| `root` | Moves the whole character through the scene |
| `torso` | Moves the body while the feet stay on the ground. Move it down for a squat |
| `hips` | Turns only the hips |
| `spine_bend` | Bends the whole back at once |
| `spine.01`, `spine.02`, `chest` | Bend one part of the back |
| `neck`, `head` | Turn neck and head |
| `shoulder` | Lifts the shoulder |
| `upper_arm_fk`, `forearm_fk`, `hand_fk` | Rotate the parts of the arm |
| `foot_ik` | Moves the foot, and the leg follows |
| `foot_roll` | Rotate it forward to stand on the toes, back for the heel |
| `knee` | The knee points to this shape |
| `toe` | Bends the toes |

Names end in `.L` for the character's left side (blue) and `.R` for its right side (red).

**Show Controls** hides controls you don't need. Click a name to show or hide it. Hold **Shift** and click to show only this group. **Face Detail** has small extra controls for lips, eyelids, nose, cheeks, teeth and tongue. It is hidden at first.

## Make an animation

1. In the timeline at the bottom, go to frame 1.
2. Pose the character and press **Key Pose**. This saves all controls on this frame.
3. Drag the blue marker in the timeline to frame 20.
4. Change the pose and press **Key Pose** again.
5. Press **Space** to play it.

**Key Selected** saves only the selected controls.

## Arms and legs: FK and IK

There are two ways to move a limb. Each arm and leg has its own switch under **Arms & Legs**.

| | How it works | Good for |
| --- | --- | --- |
| **FK** | You rotate shoulder, elbow and hand one after the other | Swinging arms, gestures |
| **IK** | You move the hand or foot, and the rest follows | Feet on the ground, hands that hold or touch something |

Legs start in IK, arms in FK. Switching never moves the limb.

![The settings of a selected hand in IK](images/marrow_arms_legs.png)

Select a hand or foot control to see its settings:

- **Moves with:** what the hand or foot follows. With *Scene* it stays in place while the body moves, for example a hand on a wall. With *Head* it follows the head, for example a hand on the cheek.
- **Stretch:** lets the limb get longer instead of stopping at full length.
- **Length:** makes the whole limb longer or shorter.
- **Elbow Follows** / **Knee Follows:** at 0, the elbow or knee pointer stays behind when the hand or foot moves.
- **Follows Body** (FK): at 0, the arm keeps its direction while the body turns.
- **FK / IK Blend:** a mix of both, for slow changes from one to the other.
- **Roll Break** (foot): how far the foot rolls before it goes up on the toes.

**To switch in the middle of an animation,** first turn on **Auto Keying**, the round button in the timeline. Marrow then saves the switch as a key on this frame.

**Convert Range** rewrites an existing animation from FK to IK or back. Choose the limb and the first and last frame.

Further down: **Head Follows Body** at 0 keeps the head level while the body moves. **Gaze Follows Head** at 0 keeps the eyes on one spot in the scene. **Iris Stays in Eye** stops the iris at the edge of the eye.

## Hands

Open **Hands** in the panel.

- Press a ready-made shape: **Relaxed**, **Open**, **Flat**, **Fist**, **Point**, **Two Fingers** or **Hold**.
- **Fist** curls all fingers, **Fan** spreads them.
- For single fingers, use the small rings on the hand.

![Two Fingers on the left hand](images/marrow_hands.png)

## Face and singing

Open **Face** in the panel and move the sliders.

![A smile with one eye closed](images/marrow_face.png)

| Slider or button | What it does |
| --- | --- |
| **Close Right**, **Close Left** | Close one eye. Below 0 opens it wide |
| **Happy** | Closes the eyes in a smile |
| **Lids Follow Gaze** | How much the eyelids follow when the eyes look up or down |
| **Blink** | Adds a natural blink, with keys, on the current frame |
| **Raise** | Brows up or down |
| **Sad / Angry** | Below 0 sad, above 0 angry |
| **Frown / Smile** | Below 0 frown, above 0 smile |
| **A I U E O** (sliders) | Mouth shapes for speaking and singing |
| **Chin Drops** | How far the chin goes down with these shapes. Lower looks more like drawn animation |
| **Key Face**, **Relax Face** | Save the face on this frame, or bring it back to normal |

**Lip sync for a song**

1. Go to the frame where a sound starts.
2. Press the button **A**, **I**, **U**, **E** or **O** that fits the vowel. It sets the mouth and saves a key.
3. Press **Rest** where the mouth closes.
4. Repeat for the next sound.

You can also use the controls on the face directly:

![The controls of the face](images/marrow_controls_face.png)

Move `eyes` to change where the character looks. `mouth` moves, rotates and scales the mouth.

## Hair motion

Marrow can add swing to the locks you made movable in step 2.

1. Finish the animation of the body first.
2. Open **Hair Motion** and press **Bake Motion**. Blender calculates the swing for every frame.
3. Press **Space** to play it.
4. If you change the animation later, press **Bake Motion** again. **Clear** removes the swing.

![The Hair Motion panel](images/marrow_hair_motion.png)

| Setting | Meaning |
| --- | --- |
| **Stiffness** | Higher returns faster to the styled shape |
| **Calm** | Higher stops the swinging sooner |
| **Gravity** | How strongly the hair falls when the head tilts |
| **Wind**, **Gusts** | Direction and strength of the wind, and how uneven it is |
| **Avoid Head and Body** | Keeps the hair out of the head and body |
| **Loop** | Makes the last frame flow into the first, for a repeating animation |
| **Selected Strands Only** | Bakes only the selected locks |
| **Custom Range** | Bakes only a part of the frames |

You can also pose hair by hand: select one of the small green rings and press **R**. When the first ring of a lock is selected, two more sliders appear: **Curl Along** sets how much the rest of the lock bends too, and **Baked Motion** how much of the swing is used.

## Change something later

1. Open **Set Up Character** at the top of the panel.
2. Change joints or locks as in step 1 and 2.
3. Press **Rebuild Rig**, then **Connect Meshes**.

Your animation stays. The panel reminds you when one of these two buttons has to be pressed again.

If you change the shape of a mesh, only press **Connect Meshes** again.

## Problems and fixes

**The Marrow tab is missing.** Put the mouse over the 3D view and press **N**. If the tab is still missing, tick Marrow Rig in **Edit > Preferences > Add-ons**.

**A point lands on the wrong part, such as the hand in front of the hip.** Something is in front of the place you want. Turn the view with the middle mouse button, or press **Side** in the panel, and click again.

**A joint is hidden under clothes.** Click the clothes over it, or press **Enter** if the ring looks right.

**A part of the character does not move.** Check its entry in **Parts**. It must not say *Skip*. Then select only that object and press **Connect Meshes**.

**A part bends in the wrong way,** for example glasses that bend with the face. Choose the right kind in **Parts**, here *On Head (rigid)*, and connect again.

**Skin comes through the clothes.** Select the rig, so that no mesh is selected, and press **Connect Meshes**. Marrow then connects all parts together. In extreme poses a little can still show.

**I can't see the points of my hair in Edit Mode.** An outline made with a Solidify modifier covers them. Turn on **X-Ray** (the icon with two squares at the top right of the 3D view), or hide that modifier while you select.

**The mouth stretches but does not open.** The mesh has no cut between the lips. Add one, then connect again.

**The hair does not swing.** Check that the lock is in the list of step 2, press **Rebuild Rig** and **Connect Meshes**, then **Bake Motion**.

**The controls are too big or too small.** Change **Size** in step 3 and press **Rebuild Rig**.

**Something went wrong.** Press **Ctrl+Z** to undo, as everywhere in Blender.
