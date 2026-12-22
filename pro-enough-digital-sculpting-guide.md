# The "Pro Enough" Guide to Organic Modeling & Digital Sculpting

**By Sam Posten, ProEnough LLC** · [proenough.com](https://proenough.com) · Edition 1.0 (December 2026) · Free under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Welcome! You've seen the time-lapse videos: a gray ball turns into a dragon in ninety seconds, and it looks like either a superpower or a lie. It's neither. It's a small set of brushes, a few habits, and a lot of looking. This guide teaches you the brushes and the habits, and it teaches you how to look.

Digital sculpting is the part of 3D that feels like making something with your hands. You push, pull, smooth and carve a surface instead of typing dimensions or placing points. It's how creatures, characters, miniatures, toys and film props get their shape, and it's a wonderful way into 3D for people who bounced off everything else.

You don't need to be a trained sculptor, and you don't need to know every slider. You need to be **Pro Enough**: able to start from a sphere, build a believable form in the right order, keep the mesh healthy, and carry the result to a render, a game artist or a 3D printer without panicking when something goes lumpy.

**Nomad Sculpt** is our main tool, because it's affordable, it runs on a tablet you may already own, and it's deep enough to grow into. **Blender's Sculpt Mode** is the free desktop path, and we'll give you its equivalent wherever it matters. **ZBrush** and a few others get a fair look too. The ideas transfer to all of them.

Here's the route. **Part 1** covers what digital clay is, choosing an app and hardware, and finding your way around. **Part 2** is the everyday toolbelt: brushes, masks, symmetry, resolution, cutting and layers. **Part 3** is the artist's half: form, silhouette, planes, anatomy, color and light. **Part 4** is one running project, **"The Mosk,"** an original horned bog creature taken from a plain sphere to a painted, rendered, print-ready bust, with a checkpoint at every stage. **Part 5** covers the real world: retopology, baking, exporting, printing, practice, ethics, and the "My sculpt went lumpy, now what?" playbook. The appendices are a cheat sheet, a glossary, a reading list and answers to the exercises.

*Last updated: December 2026, against the official manual for Nomad Sculpt 2.13 and Blender 5.3. Apps in this field update often, and buttons move, so double-check tool names, prices and platform support before you buy or follow a step to the letter.*

---

## Part 1: Digital Clay Basics

<style>p:has(> img) { break-after: avoid; page-break-after: avoid; }</style>

### 1. Why Sculpt Digitally? (And the 90-Second History Lesson)

Clay is one of the oldest art materials there is, and it's still great. So why do it on glass?

- **Undo.** Real clay has never offered this.
- **Symmetry.** Sculpt half a face and get the other half for free.
- **No gravity, no drying, no armature.** Wings and horns stay where you put them.
- **It goes places.** The same sculpt can become a render, a game character, a printed figure or a film creature.
- **It's cheap to practice.** A thousand bad heads cost you nothing but time, and a thousand bad heads is roughly how people get to good ones.

What you give up is touch. You can't feel the form with your thumbs, so you have to replace feeling with looking: turning the model constantly, changing the light, checking the outline. A surprising amount of this guide is about that.

#### The 90-Second Origin Story

1. **Before computers,** film creatures and toys were sculpted by hand in clay and plaster. When studios wanted a digital version, they often scanned a physical sculpture.
2. **1999: ZBrush appears.** Pixologic showed ZBrush at the SIGGRAPH conference. It grew into the program that made it practical to push millions of polygons around as if they were clay.
3. **The 2000s and 2010s:** sculpting became a standard step in film and game production. Other sculpting tools arrived, and Blender added its own Sculpt Mode, which put the technique in reach of anyone with a computer.
4. **The browser moment:** a French developer, Stéphane Ginier, released **SculptGL**, a free sculpting tool that runs in a web page. Later he built something much bigger.
5. **2020: Nomad Sculpt.** Ginier's app brought serious sculpting to tablets for the price of a lunch out. Desktop versions for Windows and macOS followed, starting with a public beta in 2025.
6. **Now:** Maxon, which acquired ZBrush's maker around the turn of 2022, ships ZBrush on the iPad as well as the desktop. A tool that needed a workstation now fits in a backpack.

> **Try It Yourself (5 mins):** Take any soft thing you can shape: modeling clay, sticky tack, even bread dough. Make a ball, then try to make it look like *an animal head seen from across the room*. No eyes, no texture. Notice what you did first. If you squashed and pulled the big shape before adding anything, you already have the right instinct. If you went straight for the eyes, Section 14 is for you.

### 2. Digital Clay vs. Polygons: What You're Really Pushing

The word "clay" is a friendly lie, and knowing how it lies will save you hours.

There's no solid stuff inside a digital sculpt. There's only a **mesh**: a skin made of points (**vertices**), joined by edges into small flat faces (**polygons**). A brush doesn't move clay. It moves the points under your stylus, and the skin stretches to follow.

Three consequences follow, and most beginner trouble comes from one of them:

- **Detail needs points.** A wrinkle can't exist where there aren't enough vertices to describe it. If your brush seems to do nothing, or makes a chunky mess, you've probably run out of resolution.
- **Pulling stretches the skin.** Drag a horn out of a sphere and the same few polygons have to cover a much longer shape. Section 11 is entirely about fixing this.
- **The inside is empty.** Two overlapping shapes are two skins passing through each other, not one lump. They only become one when you tell the software to merge them.

#### Sculpting, Polygon Modeling and CAD Are Different Jobs

| Approach | You work by | Great for | Poor at |
|---|---|---|---|
| **Digital sculpting** | Pushing a dense surface with brushes | Creatures, characters, cloth, rocks, anything grown or worn | Exact sizes, flat panels, holes that must fit a bolt |
| **Polygon modeling** | Placing and extruding individual faces | Props, vehicles, buildings, game-ready meshes | Wrinkles, muscles, irregular organic form |
| **CAD** | Dimensions, sketches and constraints | Machine parts, enclosures, anything that must fit | Faces, folds, anything you'd call "expressive" |

They combine well. A game character is often sculpted first and then rebuilt with clean polygons over the top. *(The Pro Enough Guide to 3D Modeling covers polygon work, and the Pro Enough Guide to 3D Printing & CAD covers parametric parts.)*

A useful analogy: polygon modeling is folding paper, CAD is machining, and sculpting is, well, sculpting. If you'd describe the object with measurements, use CAD. If you'd describe it with adjectives, sculpt it.

> **Try It Yourself (4 mins):** Sort these into sculpt, polygon-model or CAD, and give your reason: (a) a gargoyle, (b) a bracket for a shelf, (c) a low-detail street lamp for a game, (d) a crumpled leather glove, (e) a phone stand with a dragon's face on the front. *(One of them wants two tools.)*

### 3. Choosing Your Sculpting App

People argue about this far more than it deserves. Form, proportion and planes don't care which icon you tapped. Pick one, make ten sculpts, and then decide whether you were wrong.

| App | Runs on | Rough cost (check current pricing) | Best for |
|---|---|---|---|
| **Nomad Sculpt** | iPad, iPhone, Android, Windows, macOS | One-time purchase, about \$20 on the US App Store; about \$35 for a desktop license covering two computers; Android has a free trial with an in-app unlock | Beginners, tablet artists, anyone allergic to subscriptions |
| **Blender** | Windows, macOS, Linux | Free and open source | The whole pipeline in one place: sculpt, retopology, rigging, rendering |
| **ZBrush (desktop)** | Windows, macOS | Subscription, reported around \$49 a month or \$399 a year | Studio work, huge polygon counts, the deepest sculpting toolset |
| **ZBrush for iPad** | iPad | Limited free plan; paid plan reported around \$10 a month or \$90 a year; included with desktop | ZBrush users who want to travel, and learners aiming at studio jobs |
| **3DCoat** | Windows, macOS, Linux | Paid, perpetual or subscription | Voxel sculpting plus strong texturing and retopology |
| **SculptGL** | Any modern web browser | Free | Trying the idea in the next sixty seconds |

A few honest notes:

- **Nomad purchases don't travel between stores.** The iPad version, the Android version and the desktop version are separate purchases, because each store handles its own licenses. Decide where you'll sculpt before you buy.
- **ZBrush is the industry's common language** in film, games and collectibles. If a job there is your goal, learn it eventually. Its interface is famously its own thing, so it's a perfectly good *second* sculpting app. Check the free iPad plan's limits before you commit a project to it: at the time of writing, Maxon's own comparison says it can't export models and lacks Apple Pencil pressure.
- **Blender's sculpting is good,** and its price is unbeatable. The cost is complexity: it's an entire studio, and sculpting is one room.
- **Mudbox is on its way out.** Autodesk stopped selling new subscriptions in 2026. Old tutorials still teach good habits, but don't build your future on it.

```mermaid
flowchart TD
    A["Where will you actually sculpt?"] --> B["On the couch, with a tablet"]
    A --> C["At a desk"]
    B --> D["Nomad Sculpt"]
    C --> E["Is a budget of zero a hard rule?"]
    E -- "yes" --> F["Blender Sculpt Mode"]
    E -- "no" --> G["Aiming for a film or games studio?"]
    G -- "yes" --> H["ZBrush, plus some Blender"]
    G -- "not yet" --> I["Nomad desktop or Blender"]
```

> [!TIP]
> **Still can't decide?** If you have an iPad and a pencil, get Nomad. If you don't, install Blender. Both let you follow every section of this guide.

> **Try It Yourself (3 mins):** Nomad's website links to a web demo, and SculptGL runs in a browser too. Open either one and give yourself three minutes with a sphere. Your only goal is to find out whether you enjoy it.

### 4. Hardware, Comfort and Your Hands

You can sculpt with a mouse, in the sense that you can eat soup with a fork. A **pressure-sensitive stylus** changes everything: press lightly for a whisper of clay, press harder for a slab.

#### What You Need

- **Tablet route:** an iPad with an Apple Pencil that supports pressure, or an Android tablet with its own pressure pen (Samsung's Galaxy Tab line is the usual example). Not every pencil sold for an iPad senses pressure. Apple's cheaper USB-C Pencil doesn't, so read the spec line before you buy.
- **Desktop route:** any reasonably modern computer plus a pen tablet. A small screenless one is fine, and many artists never upgrade.
- **Memory matters more than you'd think.** Every vertex lives in RAM. Nomad's manual says most devices handle about one million polygons easily, and that running out of memory is the usual reason for a crash while saving or remeshing. A used recent iPad Pro is a better buy for this than a new budget tablet with little memory.

Nomad's own FAQ recommends the newest iPad you can afford, and says Android tablets generally run it more slowly, though plenty of people are happy on them. If you're on Android, run the free version on your device before paying. One feature really is missing there: the add-on **Quad Remesher** (Section 32) is offered on iOS and desktop but not on Android, where you use the built-in remeshers instead.

> [!NOTE]
> **Tablets get hot.** They have no fan. Heavy lighting and post-processing drain the battery and can make the device throttle. Do your sculpting in the simple shaded mode called MatCap, and turn on the fancy rendering when it's time to make a picture.

#### Look After Your Hands

Sculpting is repetitive, absorbing and done in a slouch. That's a recipe for a sore wrist and neck, and you only get one pair of hands.

- **Raise the tablet** on a stand so you aren't folded over it.
- **Move from the elbow and shoulder** for big strokes. Save the fingers for small ones.
- **Loosen the grip.** If your knuckles are white, turn up the brush intensity instead of pushing harder.
- **Keep your wrist straight,** not bent back on the edge of a table.
- **Take breaks before you need them.** Set a timer for 25 or 30 minutes. For your eyes, the American Academy of Ophthalmology suggests the 20-20-20 habit: every 20 minutes, look at something 20 feet away for 20 seconds.
- **Stop when it hurts.** Pain, numbness or tingling isn't dedication. If it keeps coming back, see a medical professional.

Breaks help the art as well. Come back after five minutes and the crooked eye you couldn't see will be the only thing you can see.

> **Try It Yourself (5 mins):** Set up your sculpting spot, then have someone photograph you from the side while you work. Check three things: is your neck bent sharply, is your wrist bent back, and are your shoulders up by your ears? Fix the worst one.

### 5. Finding Your Way Around Nomad

Nomad opens with a sphere, a tool selected and symmetry already on. That's a good sign: the app expects you to start immediately.

#### The Map

- **Right side: the Toolbox.** Every sculpting tool lives in this scrolling list.
- **Left side: the tool controls.** Two sliders set the brush **radius** and **intensity**. Below them sit **Sub** (which flips the tool to its opposite), the symmetry button **Sym**, and shortcuts such as **Smooth**, **Mask** and **Gizmo**.
- **Top left: menus for the scene and the object,** such as files, topology, materials and lighting.
- **Top right: menus for the current tool,** such as stroke settings and painting.
- **Bottom bar:** undo and redo, plus handy toggles such as **Solo** (hide everything else), **X-Ray**, **Voxel** (remesh), **Grid** and **Wireframe**. Several of these open more options on a long press.
- **The snap cube** in the corner jumps to front, side or top views. Tap a side.

On a small screen, menus fold together. You can reorder the shortcut bars and mirror the whole layout for left-handed use from the **Interface** menu.

#### The Gestures

| You want to | Do this |
|---|---|
| Sculpt | Drag on the model |
| Rotate the view | Drag one finger on the empty background |
| Zoom | Pinch with two fingers |
| Pan | Drag with two fingers |
| Undo | Tap with two fingers |
| Redo | Tap with three fingers |
| Focus on a spot | Double-tap the model there |
| Frame everything | Double-tap the background |
| Rotate the lighting | Drag three fingers sideways |
| Hide the interface | Tap with four fingers |

On the desktop version, drag in empty space to rotate, hold Alt (Option on a Mac) and drag to pan, and release Alt mid-drag to zoom. ZBrush users will feel at home.

#### Two Settings Worth Changing on Day One

1. **Let the pencil sculpt and the fingers steer.** In **Interface**, under the **Gesture** tab, a grid decides which input can do what. Turn off `Finger` in the `Sculpt` row and a stray palm will stop leaving dents in your work.
2. **Turn on Stats** in **Settings** so you can always see the vertex count and memory use. It's your fuel gauge.

#### Sticky Buttons, the Gotcha Everyone Meets

**Sub**, **Smooth** and **Mask** are *sticky*. **Hold** one and it works only while your finger is down. **Tap** it and it stays on. So when your Clay brush suddenly digs trenches instead of adding clay, you tapped Sub at some point. Tap it again.

> **Try It Yourself (10 mins):** Without trying to make anything, do each of these three times: rotate right around the sphere, zoom until it fills the screen, pan it to a corner, double-tap to focus, add a ridge with Clay, hold Smooth to flatten it, hold Sub to dig a groove, and undo everything. When your hands do it without your brain, you're ready.

### 6. The Free Desktop Path: Blender's Sculpt Mode

Skip this section if you're happily settled in Nomad. If you're using Blender, here's the ten-minute version of everything Section 5 covered.

1. Install Blender from `blender.org`. This guide uses version 5.3, released in November 2026.
2. Choose **File > New > Sculpting**. It opens with a sculpt-ready ball and the right layout.
3. Drag with the left mouse button (or pen tip) to sculpt.

| You want to | Blender key |
|---|---|
| Sculpt the opposite way (dig instead of add) | Hold Ctrl while you drag |
| Smooth | Hold Shift while you drag |
| Change brush size | F, then move the mouse and click |
| Change brush strength | Shift+F |
| Draw brush | V |
| Clay Strips brush | C |
| Grab brush (Nomad's Move) | G |
| Snake Hook brush (Nomad's Drag) | K |
| Inflate/Deflate brush | I |
| Crease Polish brush | Shift+C |
| Scrape/Fill brush | Shift+T |
| Mask brush | M |
| Clear the mask / invert it | Alt+M / Ctrl+I |
| Set remesh detail / run the remesh | R / Ctrl+R |

These are Blender's default shortcuts, and they're the same on Mac and Windows: on a Mac, use the Control key, not Command. Notice the happy coincidence that Shift smooths and Ctrl inverts, which is close to what other sculpting programs do.

Blender calls some familiar things by other names. Nomad's *face groups* are Blender's **Face Sets**. Nomad's *DynTopo* is **Dyntopo**. Nomad's *multiresolution* is the **Multiresolution modifier**. Most of the rest you can guess.

> [!TIP]
> **Blender users, one mindset note.** Sculpt Mode works on one object at a time (point at another and press Alt+Q to switch), and it cares about the object's scale. If brushes behave oddly, tap the object in Object Mode, press Ctrl+A and apply **Scale**. An unevenly stretched object makes an unevenly stretched brush.

> **Try It Yourself (10 mins):** Open the Sculpting template. With Grab (G) and a big brush, pull the ball into an egg, then into a pear, then into something with a neck. Don't touch any other brush. You'll be amazed how far one tool goes.

## Part 2: The Everyday Toolbelt

### 7. Primitives, the Gizmo and Working in Pieces

New sculptors try to pull everything out of one ball. Experienced ones build with **pieces**: a ball for the head, a tube for the neck, a cone for each horn. It's faster, it keeps every part adjustable, and it stops the mesh from stretching. This is called **blocking out** or making a **blockout**, and it's the most valuable habit in this guide.

#### Adding Shapes

In Nomad, open the **Scene** menu and tap **Add...**. You'll find a box, spheres, cylinder, cone, torus, plane, tube, lathe, text and even a simple head. Three choices matter early:

- **Quad Sphere** is the one to sculpt on. Its faces are spread evenly.
- **UV Sphere** has two "poles" where faces bunch up into a point. That's poor for sculpting, but handy for eyeballs if you aim a pole at the pupil.
- **Tube** draws a curve and wraps a pipe around it. It's the quickest way to make horns, tails, tentacles, fingers and hair strands.

New primitives are **live**: you can still change their size, divisions and radius with on-screen handles. When you're happy, tap **Validate** to turn the shape into ordinary sculptable mesh. That's a one-way door except for undo, so settle the proportions first.

#### Moving Things: Gizmo vs. Move

This trips up almost everybody, so let's be plain:

- The **Gizmo** moves, rotates and scales the **whole object** (or the unmasked part of it).
- The **Move** brush pushes **the surface under your brush**.

The Gizmo turns around a **pivot**. For an arm, you want the pivot at the shoulder; for a jaw, at the hinge. Use the **Pivot** options in the Gizmo toolbar to place it, then rotate. If your gizmo refuses to move, check whether **Pin** is switched on.

Axes are named by letter in every 3D program: X runs left to right in both apps. In Blender, Z is up. Many sculpting and game tools treat Y as up instead, which is why models sometimes arrive lying on their face. *(The Pro Enough Guide to 3D Math & Transformations explains why nobody agreed.)*

#### Keep the Scene Tidy

- **Name things.** "Horn_L" beats "Sphere 14" when you have thirty objects.
- Use **Clone** for an independent copy and **Instance** for a linked one. Edit one instance and they all change, which is perfect for teeth or scales.
- A **Mirror repeater** copies an object to the other side live. Shape one horn and the other follows.
- **Solo** hides everything but the selected piece when things get crowded.
- To pick another object, just tap it.

In Blender, **Shift+A** in Object Mode adds a shape, G/R/S move, rotate and scale it, and a **Mirror modifier** does the same job as the repeater.

> **Try It Yourself (12 mins):** Build a snowman, a duck and a teapot from primitives only. No brushes at all. Squint at each one: if you can tell what it is, your blockout works. Save the duck; you'll use it again in Section 12.

### 8. The Core Brushes and What Each One Does

There are dozens of brushes. You'll do most of your work with about seven. The trick is to stop thinking of them by name and start thinking about **what they do to a cross-section** of the surface. Slice through the clay under your stroke and you'd see this:

![Twelve small cross-section drawings of a surface before and after a stroke with Clay, Brush, Inflate, Layer, Move, Drag, Crease, Pinch, Flatten, Smooth, Trim and a masked Brush stroke](figures/fig_brush_profiles.svg)

*Figure 1. Simplified cross-sections for the main tools, named as in Nomad. The dashed line is the surface before the stroke and the solid line is after. Real results depend on radius, intensity, falloff and pressure.*

#### The Big Seven

| Nomad | Blender | Reach for it when |
|---|---|---|
| **Move** | Grab | Changing proportions and silhouette. Use it big, use it first. |
| **Clay** | Clay Strips or Clay | Building up mass: muscles, brows, cheeks. Your workhorse. |
| **Smooth** | Smooth (hold Shift) | Calming the surface. Use lightly; it also melts form. |
| **Crease** | Crease Polish, Crease Sharp | Lines: eyelids, mouth, folds, wrinkles. **Sub** makes a raised ridge. |
| **Flatten**, **Planar**, **Polish** | Flatten/Contrast, Scrape/Fill | Carving planes and cleaning lumps without mushing them. |
| **Inflate** | Inflate/Deflate | Fattening thin parts: lips, fingers, eyelids. |
| **Drag** | Snake Hook | Pulling out horns, ears, tentacles in one stroke. |

#### Siblings Worth Knowing Apart

- **Clay vs. Brush.** Clay fills the valleys as it adds, so it builds flat, slabby mass. Brush raises everything evenly, bumps included. If you want muscle, use Clay. If you want a soft swelling, use Brush.
- **Move vs. Drag vs. Elastic.** Move grabs what's under the brush at the start and holds on to it. Drag keeps picking up new surface as you go, which is why it pulls out long shapes. Elastic is like Move with a wider, softer pull, so big changes stay smooth.
- **Flatten vs. Planar vs. Polish.** All three push points toward a flat plane. Flatten re-measures the plane as it travels. Planar locks the plane's direction, which suits crisp facets. Polish is tuned for gently cleaning a surface that's already nearly right.
- **Crease vs. Pinch.** Crease cuts a line *and* squeezes it narrow. Pinch only squeezes, for sharpening an edge that's already there.
- **Layer** stops at a set height, so it's good for raised patterns, armor trim and scales.

#### Three Settings That Do Most of the Work

- **Radius.** Beginners sculpt with brushes that are far too small. Start with one about a third the size of the form you're changing.
- **Intensity.** Low intensity and several strokes beats one heroic stroke.
- **Falloff.** This curve decides whether a brush has a soft or a hard edge. Leave it alone until you have a specific complaint.

By default, brush size follows your screen, so **zooming in makes the same brush smaller on the model**. That's a feature. Zoom out for big forms, zoom in for small ones.

> [!IMPORTANT]
> **Smooth isn't an eraser for bad form.** It averages each point with its neighbors, so bumps shrink, but so do noses, brows and fingers. If you smooth after every stroke, you'll end up with a bar of soap. Fix the form with Move, Clay or Flatten, and use Smooth to finish.

> **Try It Yourself (15 mins):** Make a **brush sampler**. On a fresh sphere, make one stroke with each tool in Figure 1, then the same stroke with Sub on. Predict the cross-section before each stroke. Keep the file; it's a better reference than any chart, including this one.

### 9. Masking, Hiding and Face Groups

A **mask** is masking tape. Paint it on, and the taped area ignores your brushes. It turns out you can do an enormous amount with tape.

#### The Basics in Nomad

Pick **Mask** and paint, or hold the **Mask** shortcut with another tool active. **Unmask** (the Sub button) erases it. Then use the quick gestures, holding the Mask shortcut in each case:

| Do this | Result |
|---|---|
| Tap the empty background | Invert the mask |
| Drag on the empty background | Clear the mask |
| Tap a masked area | Blur its edge |
| Tap an unmasked area | Sharpen its edge |

**Blur decides what kind of transition you get.** A sharp mask edge gives a step, like a collar or a tooth meeting a gum. A blurred edge gives a smooth bend, like an elbow. If you mask a forearm, invert, and rotate it with the Gizmo, blur the elbow first or you'll get a paper fold.

#### Three Tricks That Feel Like Cheating

1. **Pose with a mask.** Mask everything except the head, blur the neck, set the pivot at the base of the neck, and rotate with the Gizmo. Instant attitude.
2. **Grow new parts.** Mask an ear-shaped patch, invert, and pull with Move or the Gizmo. The patch comes out as an ear.
3. **Extract clothing.** The Mask tool's **Extract** option turns the masked area into a new object, and its **Shell** setting gives it thickness. Mask a collar, extract it, and you have a collar that already fits.

Masks also protect finished work. When you detail the area around an eye, mask the eyelid you like.

#### Face Groups: Tape You Can Label

A **face group** is a colored tag on a set of polygons: "nose," "ears," "horns." Tagging doesn't change the surface. It lets you mask, hide or select that region with one tap, later, without repainting the mask. Face groups also guide automatic retopology and UV unwrapping in Sections 32 and 33.

**Hide** removes part of the mesh from view so you can reach what's behind it, such as the inside of a mouth. Hidden isn't deleted. If your model suddenly has a missing cheek, check Hide before you despair.

In Blender: hold Alt and drag to paint a mask, press **A** for the mask menu, and **Alt+W** for the Face Set menu. **H** hides the face set under the cursor and **Alt+H** brings everything back.

> **Try It Yourself (10 mins):** Mask the top half of a sphere with a sharp edge, invert, and scale the free half to 70% with the Gizmo. Undo, blur the mask several times, and do it again. Describe the difference in one sentence. That sentence is how you'll choose blur for the rest of your life.

### 10. Symmetry: Half the Work, and When to Stop

Faces and bodies are roughly symmetrical, so sculpt them with **Sym** on. It's on when Nomad opens. A stroke on the left cheek happens on the right cheek too.

#### Local or World?

Nomad's symmetry plane can belong to the **object** (**Local**) or to the **scene** (**World**). A small L or W on the Sym button tells you which.

- **Local:** the plane travels with the object. Right for a head, a hand, or anything symmetrical in itself.
- **World:** the plane stays in the middle of the scene. Right when an off-center object should be mirrored across the character's midline.

If symmetry acts weird, this is the first thing to check.

#### When Symmetry Drifts

Sooner or later you'll sculpt with symmetry off by accident and the halves will stop matching. In the **Symmetry** menu, choose the good side with the **Direction** arrows and tap **Mirror**. If the two sides no longer have matching polygons, Nomad offers **Cut • Mirror**, which slices the model down the middle and rebuilds the other half.

**Radial** symmetry repeats strokes around an axis, for flowers, starfish, wheels and jewelry. In Blender, all of this lives in the **Symmetry** panel, including a **Symmetrize** button.

#### Break It on Purpose

Perfect symmetry looks dead. Real faces have one eyebrow slightly higher, a nose that leans, a smile that starts on one side. So use symmetry while you build, then switch it off near the end and disturb things: tilt the head, raise a brow, nick an ear, curl one horn a bit tighter.

The usual order is: symmetrical form, then pose, then asymmetrical detail. Once you've posed the head off-center, symmetry stops working properly, so don't pose until the big work is done.

> **Try It Yourself (10 mins):** Sculpt a simple mask-like face with symmetry on. Clone it. On the copy, turn Sym off and make five small asymmetrical changes with Move. Put them side by side. Which one would you rather meet?

### 11. Resolution Strategy: Voxel, Multires or Dynamic?

This is the section that separates people who enjoy sculpting from people who fight it. **Resolution** means how many polygons you have and where they are. Get it right and brushes feel like butter. Get it wrong and everything goes lumpy, crunchy or slow.

![Four wireframe drawings of a sphere with a horn pulled out: stretched polygons, an even voxel remesh, dynamic triangles that are dense on the horn, and a sparse quad remesh with flowing rows](figures/fig_topologies.svg)

*Figure 2. The same pulled horn with four kinds of topology. The dynamic version here is a simplified stand-in, generated by a script rather than by a brush.*

#### The Problem

Look at the first drawing. One big pull, and the horn is covered by a few long, thin quads. You can't sculpt detail there because there are no points to move. You have three main ways out.

#### Way 1: Voxel Remesh, "Reskin the Whole Thing Evenly"

**Voxel remeshing** fills your shape with tiny cubes and wraps a brand-new, even mesh around them. In Nomad, tap **Voxel** in the bottom bar, or use **Topology > Voxel Remesher** to set the **Resolution** first.

- **Good for:** the blockout stage, fixing stretched areas, and **fusing several pieces into one**.
- **Costs:** anything finer than the grid disappears. Thin parts can vanish or fuse together (Nomad's **Thicken thin parts** helps). It works best on closed shapes.
- **Rule:** start **low**. Remesh whenever things stretch, and raise the resolution only when your brush can no longer make the shape you want.

Halving the size of the grid roughly **quadruples** the polygon count. Here's a real measurement from Blender's voxel remesher on this guide's own 100 mm bust:

| Voxel size | Faces | 99% of the original surface is within |
|---|---|---|
| 4 mm | 1,534 | 2.87 mm |
| 2 mm | 6,492 | 1.22 mm |
| 1 mm | 26,252 | 0.61 mm |
| 0.5 mm | 105,544 | 0.28 mm |

#### Way 2: Multiresolution, "Keep Every Zoom Level"

**Multiresolution** (or *subdivision levels*) splits every face into four, and *remembers the coarse version*. In Nomad it's **Topology > Multiresolution > Subdivide**, with a slider to move between levels.

- **Good for:** the detail stage. Drop to a low level, change the jaw with one big Move, then go back up and find your wrinkles still there.
- **Costs:** each subdivision multiplies the count by four, and it can't fix stretched areas, because it only divides what's already there.
- **Rule:** switch to multires **after** the main shape is settled.

The arithmetic gets away from you quickly. Start with 6,144 faces: one subdivision gives 24,576, then 98,304, then 393,216, then 1,572,864. Four taps, one and a half million.

> [!WARNING]
> **Topology changes erase your levels.** Voxel remeshing, dynamic topology, Trim and Split throw away the other multires levels. Nomad warns you first. Read the warning.

#### Way 3: Dynamic Topology, "Add Clay Where I Touch"

**DynTopo** adds and removes triangles under your brush as you work. In Nomad, turn it on in **Topology > Dynamic Topology**. With **Screen** detail, zooming in gives finer triangles. With **Constant**, detail stays the same everywhere.

- **Good for:** sketching freely, pulling out long shapes with Drag, and putting detail in just one spot.
- **Costs:** it's slower, it makes triangles rather than tidy quads, and it's easy to end up with a patchwork of densities. In Blender, Dyntopo can lose or corrupt painted color, UVs and Face Sets.

#### Choosing

```mermaid
flowchart TD
    A["Is the big shape still changing?"] -- "yes" --> B["Parts are separate, or the mesh is stretched?"]
    A -- "no, it's settled" --> C["Multiresolution: subdivide, then detail"]
    B -- "yes" --> D["Voxel remesh, at low resolution"]
    B -- "no, I'm sketching freely" --> E["Dynamic topology"]
    E -- "done sketching" --> D
    D -- "shape settled" --> C
    C -- "big change needed" --> F["Drop to a low level and use Move"]
    F --> C
```

A dependable default for your first twenty sculpts: **primitives, voxel remesh at low resolution, sculpt, remesh a bit finer, sculpt, then multires for detail.** Keep DynTopo for play.

#### How Many Polygons Is Enough?

Use the fewest that hold the form you're working on.

| Stage | Rough face count for one bust | You should be able to see |
|---|---|---|
| Blockout | 1,000–10,000 | Big masses only |
| Secondary forms | 20,000–100,000 | Eyelids, lips, muscle shapes |
| Fine detail | 300,000–2,000,000 | Wrinkles, pores, scales |

Those are working ranges, not laws. If you can't make lumps, that's the *advantage* of low resolution: with few points, there's nowhere for lumps to hide.

> **Try It Yourself (10 mins):** (a) A mesh has 8,000 faces. How many after three subdivisions? (b) A voxel remesh at a 2 mm grid gives you about 6,500 faces. Roughly how many at 0.5 mm? (c) In your app, pull a long horn from a sphere, turn on the wireframe, and voxel remesh it. Watch the long quads turn square.

### 12. Cutting, Combining and Building with Tubes

Sometimes you don't want to push clay. You want a knife or some glue.

#### Knives

- **Trim** slices off whatever you lasso or draw a line around, then fills the hole. Use it for flat bases, cut-off necks and quick silhouettes.
- **Split** does the same but keeps the cut piece as a separate object. That's how you make a removable horn or a two-part mold.
- **Project** flattens the surface to your line without adding or removing polygons.

These cuts go straight through the model along your line of sight. So **snap to a front or side view and switch to an orthographic camera first**. With a perspective camera, "straight through" isn't straight, and Nomad's Trim tool warns you about it.

#### Glue

You have two pieces overlapping: a neck and a head. Three commands sound similar and do very different things:

| Command | What happens | Use it when |
|---|---|---|
| **Join** | Both meshes live in one object. The overlap is still inside. | You want to move them together |
| **Voxel merge** | One new, even skin around everything | You want to keep sculpting across the seam |
| **Boolean** | A clean cut-and-stitch that keeps the original polygons | Hard edges matter, and both pieces are watertight |

In Nomad, the last two live under **Scene > Boolean...**, and **visibility is the switch**: if both objects are visible, they unite. If you hide one, it's *subtracted* from the visible one. Hide both, and you keep only the overlap. It's odd for a day and then quite elegant.

After a voxel merge, the join looks like two balls of clay pressed together. Work Clay across the seam, then smooth it, and the seam becomes a neck.

> [!CAUTION]
> **Save a copy before you merge.** Once fused, the pieces can't be separated again except by undo or by cutting. Clone the parts, hide the originals, and merge the clones.

#### Tubes

Horns, tails, tentacles, ropes and hair strands all start the same way: draw a **Tube** along the path, adjust its points and radius, then **Validate**. You can set different radii along the curve for a taper. It beats pulling a horn with Drag, because the curve stays editable until you commit.

**Lathe** is the tube's cousin. You draw half a profile and it spins it into a solid: vases, plinths, eyes, buttons, chess pieces.

In Blender, look for **Box Trim** and **Lasso Trim** in the Sculpt toolbar, the **Boolean** modifier, and the same Ctrl+R voxel remesh after joining objects with Ctrl+J.

> **Try It Yourself (15 mins):** Take the duck from Section 7. Clone it. On one copy use **Join**, and on the other use **Voxel merge**. Turn on the wireframe and look where the neck meets the body. Then try to smooth across the seam on each. Which one behaves like clay, and why?

### 13. Layers, History and Not Losing Your Work

#### Sculpt Layers

A **layer** records changes separately, with a slider for how strongly they apply. Put wrinkles on a layer and you can turn them down to 60%, switch them off to check the form, or delete them without touching the face underneath.

- Create layers in the **Layers** menu with **Add layer**. Tap one to make it active, and tap **Base** to go back to the main sculpt.
- Sculpting on layers is **additive**, so their order doesn't matter for shape. It does matter for paint, just like in a 2D painting app.
- A layer's **offset** can go below zero, which is a fun trick: it turns bumps into dents and a smile into a frown.
- **Del Layer**, the Delete Layer tool, erases just part of a layer.
- Primitives can't have layers. **Validate** first.
- A voxel remesh keeps your layers but lowers their quality. Do your remeshing *before* you put fine detail on layers.

A sensible set for a creature: `wrinkles`, `skin texture`, `scars`, `paint base`, `paint detail`. In Blender, the nearest equivalent for shape is **Shape Keys**, which work differently and don't survive a remesh, so many people simply save versions instead.

#### History and Saving

Undo is deep, but it isn't a backup. Losing a sculpt is a rite of passage you can skip:

- **Save As... with numbers.** `mosk_01`, `mosk_02`, `mosk_03`. Make a new one before every remesh, merge or decimation.
- **Turn on Auto Save** in the Files menu, and know its limit: Nomad doesn't save in the background when you leave the app.
- **Save before you render or remesh.** Those are the moments memory runs out.
- **Get it off the device.** Copy the project file to cloud storage or a computer now and then. Exporting a copy in Nomad's own format keeps layers, paint and separate objects intact.
- **Undo, then sculpt, and the future is gone.** If you step back twenty moves and make a stroke, those twenty moves are lost.

> **Try It Yourself (8 mins):** On any sculpt, add a layer called `test` and cover it with ugly bumps. Slide it to 50%, then 0%, then make its offset negative. Then delete it. You've just learned to experiment without fear, which is the whole point of layers.

## Part 3: Seeing Form, Color and Light

### 14. Form Before Detail: Primary, Secondary, Tertiary

If you remember one idea from this guide, make it this one. Good sculptors work from **big to small**, and they don't move on until the current size is right.

![Three clay renders of the same horned creature bust: smooth big masses, then added brows, eyes and nose, then added wrinkles, horn rings and warts](figures/fig_form_hierarchy.svg)

*Figure 3. One creature at three stages. All the personality is decided in the first two. The third is seasoning.*

- **Primary forms** are the big masses: skull, muzzle, neck, shoulders, horns. They decide the silhouette. If a stranger across the room can tell what it is, they're working.
- **Secondary forms** are the features on those masses: brow ridge, eye sockets, cheekbones, lips, big muscles, large folds. They decide the character.
- **Tertiary forms** are surface: wrinkles, pores, scales, scratches. They decide the material and the age.

#### The Classic Beginner Mistake

It's adding pores to a potato. Detail is satisfying, and it *feels* like progress, so we rush there. But detail can't rescue weak form, and it makes weak form harder to fix, because now there are pores in the way.

The best defense is mechanical: **let the resolution stop you**. If your mesh has 5,000 faces, you *can't* sculpt pores. Stay low on purpose until the big shapes are right.

#### Rest Areas

Detail needs contrast to be visible. If every inch is wrinkled, the eye has nowhere to land and it all turns to noise. Put your densest detail where you want people to look (usually around the eyes and mouth) and leave quieter areas elsewhere. In Figure 3 the forehead and muzzle are busy, and the neck and chest are calm.

Real skin follows this logic as well. Wrinkles collect where things bend, and skin stays smoother where it's stretched over bone.

#### A Rough Time Budget

For a two-hour study, try an hour on primary forms, forty minutes on secondary, and twenty on tertiary. Most beginners do that in reverse.

> **Try It Yourself (20 mins):** Set a timer. Spend twenty minutes on an animal head using **only Move**, with no more than about 5,000 polygons. You're not allowed any other brush except Smooth. When the time's up, look at it from across the room.

### 15. Gesture and Silhouette

**Silhouette** is the outline of your sculpt against the background. It's the first thing anyone reads, and it works at thumbnail size, in bad light, from across a store. Great character designs are recognizable as solid black shapes.

![Six solid black silhouettes of a horned bust, three designs seen from the front and the side: wide and low, balanced, and tall and narrow](figures/fig_silhouettes.svg)

*Figure 4. Three versions of one creature. Nothing changed but proportion, yet A looks stubborn, B looks grumpy, and C looks a bit aristocratic.*

#### How to Check a Silhouette

In Nomad, set the background to a light flat color, then switch **Shading** to **Unlit** and paint or tint the model dark. In Blender's viewport shading menu, choose **Flat** lighting with a single dark color. Now turn the model slowly.

Ask three questions:

1. **Can I tell what it is?**
2. **Is the outline interesting from more than one angle?** If it only works from the front, you've made a relief carving.
3. **Are there clear big, medium and small shapes?** Three bumps the same size are boring. One huge, one middling and one tiny are interesting.

Use the **Move** brush with a large radius to change the outline. It's the fastest and most powerful edit you can make at any stage, including the end.

#### Gesture: The Line Running Through It

**Gesture** is the overall flow of a pose, the curve you'd draw if you had one second. A standing figure isn't a stack of parts; it's a line that starts at the head, sways through the spine and lands in a foot. Even a bust has gesture: does the neck thrust forward, or pull back? Is the chin up?

The opposite of gesture is stiffness, and stiffness usually comes from straight lines and right angles. Limbs are gentle curves that alternate from side to side: the calf's bulge isn't level on both sides, and neither are the bulges on the forearm. *(The Pro Enough Guide to Sketching, Drawing & Painting has a whole section on gesture drawing. Ten minutes of it before a sculpting session is time well spent.)*

> **Try It Yourself (15 mins):** Make three copies of one simple head. With Move only, push one toward **wide and heavy**, one toward **tall and thin**, and one toward **leaning forward**. View all three as silhouettes. Write one adjective under each.

### 16. Thinking in Planes

A **plane** is a flat-ish area facing one direction. Light treats each plane differently, so planes are what make a face read as a face, even with no detail at all. Beginners see a cheek as "round." Sculptors see a front of the cheek, a side of the cheek, and the turn between them.

![Planar head drawings from the front, three-quarter and side, built from flat facets with labels for the forehead front, socket, cheek front, chin, temple turn, side of the face and under the jaw](figures/fig_head_planes.svg)

*Figure 5. A simplified planar head. Each facet is an area that faces roughly one way, so it catches roughly one brightness.*

#### The Planes That Matter Most

- **The front of the face is not wide.** The head is more like a rounded box than a ball. There's a front, two sides, and a turn at the temples and cheekbones. A missing side plane is the reason so many first heads look like a face drawn on an egg.
- **The eyes sit in sockets,** set back behind the brow and the cheekbone. The brow plane faces down a little; that's why eyes are usually in shadow.
- **The nose is a wedge** with a top, two sides and an underside.
- **The muzzle curves.** Lips wrap around the teeth like tape around a can. They aren't stuck on a flat wall.
- **The jaw has an underside.** Look up someone's chin and you'll see a clear plane between chin and neck.

#### How to Sculpt with Planes

1. Get the big mass with Move and Clay.
2. Use **Planar**, **Flatten** or **Polish** (Blender: **Scrape/Fill**) with a fairly large radius to cut the main planes in, as though you were whittling. Leave the edges visible.
3. Check them with a strong light from one side.
4. Only then soften the turns between planes, and **not all of them equally**. Bone gives a crisper turn; fat and muscle give a soft one.

Nomad can also show you this at once: turn off **Smooth shading** in Settings on a low-resolution mesh, and you'll see facets.

Planes apply to everything, not just heads. A forearm is a box near the wrist and a rounder shape near the elbow. A thigh has a front, an outside, a back and an inside. If something looks doughy, it's almost always missing its planes.

> **Try It Yourself (25 mins):** Sculpt a head **using no curves**: flat facets only, like Figure 5. Aim for about twenty planes on the face. Don't smooth at all. Then light it from the side and take a screenshot. It'll look more like a person than your smooth ones do.

### 17. Proportions: Guides, Not Rules

Proportion means how big the parts are compared with each other. Our eyes are brutally good at spotting a wrong one, even when we can't say what's wrong. Guides help you start in the right neighborhood.

#### The Head

![Line drawings of a head from the front and the side with guide lines at the crown, hairline, brow, eye line at halfway, base of the nose and chin](figures/fig_head_proportions.svg)

*Figure 6. Common starting proportions for an adult head. The solid line across the middle is the one people get wrong.*

- **The eyes are halfway down the head.** Not halfway down the *face*. Everyone puts them too high, because we ignore the skull above the forehead.
- **Hairline to brow, brow to base of nose, and base of nose to chin** are roughly equal thirds.
- **The head is about five eye-widths across,** with about one eye-width between the eyes.
- **Ears sit roughly between brow and base of nose,** and *behind* the middle of the head in side view.
- **From the side, a head is almost as deep as it is tall.** Beginners cut off the back of the skull.
- Children break these guides on purpose: big cranium, small jaw, and eyes *below* halfway. That's the recipe for "cute" in character design too.

#### The Body

![Four mannequin figures measured in head heights: three heads, five heads, seven and a half heads and eight and a half heads, with the crotch line marked on each](figures/fig_body_proportions.svg)

*Figure 7. Bodies measured in heads. Changing this one number changes who the character is.*

Artists measure bodies in **heads**: how many of the figure's own heads tall it is. A typical adult is around seven to seven and a half. Heroic figures are drawn at eight or more. Stylized characters might be three to five. More useful landmarks for an adult:

- The **crotch is about halfway** down the body.
- **Elbows** hang near the waist, and **wrists** near the crotch.
- An open **hand** is about as long as the face from chin to hairline.
- A **foot** is about as long as the forearm.

#### Why "Guides, Not Rules"

These are averages and artistic conventions. Real people vary enormously with age, sex, ancestry, disability and plain luck, and **no face or body is wrong for missing a guideline**. If you're sculpting a specific person, trust your reference over the chart every time. If you're sculpting a creature, break one proportion deliberately and keep the others believable.

> **Try It Yourself (10 mins):** Find a front-on photo you're allowed to use, such as one of yourself. Measure crown to chin, then crown to eye line. Divide. Then measure your sculpted head the same way. (b) If a figure is 180 cm tall and 7.5 heads, how tall is its head? What about a 24 cm toy that's 3 heads tall?

### 18. The Skull and the Face

You don't need to memorize the names of all the bones in the skull. You need to know where the hard parts are, because bone sets the landmarks and everything else hangs off them.

![Simplified drawings of a skull as an egg with a hinged jaw wedge, a torso as a ribcage and pelvis joined by a soft waist, and a hand with its joints lying on curved arcs](figures/fig_simple_masses.svg)

*Figure 8. Three complicated things reduced to simple masses. Start here, then add.*

#### Build a Head in This Order

1. **Braincase:** an egg, longer front to back than side to side.
2. **Jaw wedge:** starts in front of the ear, runs down, then turns forward to the chin. The turn is the **angle of the jaw**.
3. **Side planes:** flatten the sides so the head stops being a ball.
4. **Sockets:** push two big, shallow hollows. They're larger than you think, about where a pair of aviator sunglasses would sit.
5. **Cheekbones:** the arch from beside the nose back toward the ear. It's where the front of the face turns into the side.
6. **Nose wedge, muzzle barrel, chin.**
7. **Eyeballs:** add them as **separate spheres**. Then build the lids *around* them.
8. **Ears** last. They're intricate, so rough in a tilted C-shape and come back later.

#### Eyes, Lips, Nose, Ears

- **Eyes:** An eyeball is a ball, and lids are thick little blankets wrapped over it. They have an edge with visible thickness. The upper lid usually covers the top of the iris. The inner corner tends to sit a bit lower than the outer one. From the side, the upper lid sticks out further than the lower.
- **Lips:** Think of three soft masses on top and two below. The line *between* the lips is the most important line, and it's never straight. The corners tuck in.
- **Nose:** bone at the top, softer cartilage below. The nostrils open downward and outward, so from the front you mostly see their rims.
- **Ears:** they tilt back slightly, and the back of the ear stands off from the head. Learn one ear well and reuse it.

#### Expression Lives in a Few Places

Brows, lids and mouth corners do nearly all the talking. Raise the inner brows for sadness. Lower and pinch them for anger. A real smile pushes the cheeks up and squeezes the lower lids; a smile with only the mouth looks fake. Test an expression by covering half the face. If the eyes say one thing and the mouth another, that's either a mistake or a very good character.

> **Try It Yourself (30 mins):** Sculpt just the primary and secondary forms of a skull: braincase, sockets, cheek arch, jaw. No teeth. Clone it, and build a face on top of the clone with Clay. You've now done, in half an hour, the thing that improves portraits fastest.

### 19. Bodies and Hands Without the Medical Degree

Anatomy is a deep well. Here's a bucket.

#### The Torso Is Two Boxes and a Hinge

The **ribcage** is a rigid egg. The **pelvis** is a rigid block. Between them is the **waist**, which is soft and does all the bending. Every torso pose comes from tilting and twisting those two solid masses against each other. When weight shifts to one leg, the hips tilt one way and the shoulders tend to tilt the other. That counter-tilt has a name, **contrapposto**, and it's the difference between a person and a mannequin.

#### Muscle Groups That Show

Think in groups, not Latin. These are enough for a stylized figure:

| Group | What it looks like | Remember |
|---|---|---|
| Shoulder cap | A teardrop over the top of the arm | It points down into the arm, between the muscles in front and behind |
| Chest | Two fans from the breastbone to the upper arm | They tuck *under* the shoulder cap |
| Upper back | A kite from the skull to mid-back | It makes the slope from neck to shoulder |
| Side back | Wide wings under the arms | They give the torso its V shape |
| Upper arm | One mass in front, one behind | The front bulge sits lower than you'd think |
| Forearm | Thick near the elbow, bony at the wrist | It twists when the hand turns over |
| Belly | A soft front between ribs and pelvis | Not everybody has a six-pack, and few show it relaxed |
| Buttocks and thigh | The biggest masses on the body | The outer thigh is flatter; the front is a long curve |
| Calf | Two bulges, inner one lower | It narrows into a hard, flat heel cord |

**Muscles attach across joints and overlap like shingles.** If your figure looks like a bag of walnuts, you've made each muscle a separate balloon. Smooth across the group, then restate only the borders that show.

**Bone is close to the surface** at the collarbones, elbows, wrists, kneecaps, shins and ankles. Those spots stay crisp on nearly every body, muscular or soft, so they're your landmarks.

#### Hands

Hands frighten everyone. Do this:

1. Make the palm a **slightly bent block**, wider at the fingers.
2. Give the **thumb its own wedge**, coming off the side and facing across the palm.
3. Draw fingers as **tubes with three segments**. The thumb shows two, plus the wedge.
4. Line up the knuckles on **arcs, never straight lines** (Figure 8). The middle finger is usually the longest.
5. Pose fingers in a gentle fan, each curled a bit differently.

Use separate objects for the fingers until the pose is right, then voxel merge. Watch the remesher: fingers that nearly touch will be fused together, so spread them first.

> **Try It Yourself (30 mins):** Put your own hand flat on the desk and block it in with one box, five tubes and a wedge. Compare: which fingertip reaches highest? Do your knuckles make an arc? Then curl your real fingers and notice that the tips all aim toward one area at the base of the thumb.

### 20. Creatures and Stylized Characters

Creatures let you break the rules, which only works if you know which ones you're breaking.

#### Believable Creatures Borrow

Nature has already solved most design problems. Pick real animals for the *structure* and mix them:

- **One main animal** for the skull and jaw, so the head makes mechanical sense.
- **One or two accents** from elsewhere: a goat's horns, a toad's skin, a bat's ears.
- **A reason.** Where does it live? What does it eat? Eyes at the front suggest a hunter; eyes on the sides suggest something that gets hunted. Thick horns need a thick neck to carry them.

Then check three questions. **Could the jaw open? Could the neck hold that head up? Where do the horns attach to the bone?** If you can answer them, viewers believe you without knowing why.

#### Stylizing Is Choosing

Style isn't "less detail." It's exaggerating what matters and dropping what doesn't.

- **Shape language:** round shapes feel friendly, squares feel solid and stubborn, triangles feel sharp or dangerous. Choose a dominant one and repeat it everywhere.
- **Push one proportion** hard: giant hands, tiny legs, an enormous brow. Pushing everything cancels out.
- **Straights against curves.** Put a long simple line opposite a bumpy one. The calm side makes the busy side look better.
- **Clean surfaces.** Stylized work has *fewer* forms, so each one must be crisp. It's harder than it looks, and Polish and Planar earn their keep here.

#### Avoiding the Generic Monster

If your creature could be swapped into any game without anyone noticing, go back and give it one specific, slightly silly fact. *It collects spoons. It's afraid of wasps. It's very old and very tired.* Then sculpt that. A tired creature has heavy lids and a forward-hanging head; an anxious one has raised brows and a tight mouth. Personality beats spikes.

> **Try It Yourself (20 mins):** Write three columns: five animals, five habitats, five moods. Pick one from each at random. Do a ten-minute, low-resolution head for the result. Repeat once. Keep the one that made you laugh.

### 21. Hair, Cloth, Scales and Surface Detail

This is the fun stuff, and the same principle applies to all of it: **big shapes first, then break them up.**

#### Hair

Don't sculpt hairs. Sculpt **clumps**.

1. Block the whole hairdo as one mass, like a helmet. Get its silhouette right.
2. Divide it into five to ten large clumps that follow the direction of growth.
3. Split some of those into medium clumps, and add a few thin strays that cross over.
4. Cut a few deep Crease lines between clumps. Leave the middles of the clumps quiet.

Tubes with a flattened profile make excellent stylized strands. Vary the widths; equal strands look like noodles.

#### Cloth

Folds aren't random. They come from **tension points**: a shoulder, a knee, a belt, a pinned corner. Fabric hangs from them, stretches between them and bunches up below them.

- Find the points first. Folds **radiate** from them.
- Hanging cloth makes long tubes that widen as they fall.
- A sharp bend, such as an inner elbow, squeezes out short zigzag folds.
- Fold tops are often rounded and the valleys tight, or the other way round for crisp fabrics. Decide which, and stay consistent.
- Thin fabric has many small folds; heavy wool or leather has a few fat ones.

Extract a jacket with a mask, give it thickness, then sculpt. Blender has actual simulation brushes, such as **Drag Cloth** and **Pinch Folds Cloth**, that make fabric behave while you push it. They like a fairly low resolution.

#### Scales, Pores and Texture

An **alpha** is a grayscale picture that shapes your brush, like a rubber stamp. White pushes fully, black does nothing.

- Nomad's **Stamp** tool raises one alpha at the size you drag. Any brush can also use an alpha from its **Stroke** settings.
- Set the stroke type to **Roll** to repeat an alpha along a line, for stitching, rope or chain.
- **VDM** stamps can make overhanging shapes that a plain alpha can't, such as a curled scale or an ear.
- Place large, important scales **by hand**. Use alphas for the small filler between them. Stamped texture everywhere looks like wallpaper.
- Put it on a **layer** and turn it down. Texture nearly always looks better at two-thirds of the strength you first gave it.

Direction matters. Pores stretch along the lines where skin folds, scales overlap away from the head, and wood grain runs along the branch. Detail that follows the form explains it. Detail that ignores the form hides it.

> **Try It Yourself (20 mins):** Drape a cloth over a chair and look at it for two full minutes. Find the tension points. Then sculpt a small square of hanging cloth from one pinned corner with no more than seven folds.

### 22. Painting and Materials in Nomad

Paint can tell a story that form can't: blood under the skin, dirt in the creases, sun on the horns.

#### Vertex Paint and PBR in Plain English

Nomad stores color **in the vertices themselves**. You can paint right away, with no UV maps. The catch follows from Section 2: **paint is only as sharp as your mesh is dense**. A crisp eyelash line needs plenty of vertices under it. Subdivide before you paint fine detail.

Materials use **PBR**, short for *physically based rendering*: you describe what the surface *is*, and the renderer works out how light behaves. You need three sliders:

| Channel | Low | High |
|---|---|---|
| **Roughness** | Wet, polished, glossy | Dry, chalky, matte |
| **Metalness** | Not metal (skin, horn, cloth, stone) | Bare metal |
| **Color** | Dark | Light |

Metalness is nearly a yes-or-no question; stay near 0 or 1. **Roughness is the secret weapon.** Vary it and a flat paint job wakes up: glossy eyes, a damp nose, dry horns. It only shows in the **Lit (PBR)** shading mode, so if your roughness paint seems to do nothing, you're probably in MatCap.

#### A Five-Layer Paint Recipe

1. **Base.** Pick a color, tap **Paint all**, and fill each part. Choose something mid-toned, never pure white or black.
2. **Big color zones.** On real faces, the forehead is often yellower, the middle of the face redder, and the jaw cooler. Creatures can use the same three-zone idea in any palette. Keep it soft.
3. **Darks in the recesses.** The Mask tool's **Cavity** option selects creases for you. Mask, invert if needed, and paint a darker, warmer version of the base. Never plain black.
4. **Lights on the high points.** Brush a lighter, drier color over brow, nose, knuckles and horn ridges. Miniature painters call this drybrushing.
5. **Accents.** Eyes, wet areas, scars, freckles. Small, sharp and few.

Put each step on its own **layer** so you can turn it down. You'll want to.

#### Color Without Guessing

- **Value first.** If the paint works in grayscale, the hues are almost a free choice. Many painters check by viewing a desaturated screenshot.
- **One dominant color, one supporting, one accent.**
- If you're colorblind, you're in good company. Lean on value and on roughness contrast, name your swatches, and use a color picker's numbers instead of your eyes.

Colors can look darker or duller under PBR lighting than in the swatch. That's the lighting. Judge paint under a neutral environment, and flip to **Unlit** to see the raw color.

In Blender, paint in Sculpt Mode with the **Paint** brushes. The color is stored as a **color attribute**, and you'll need to connect it to the material to see it in a render.

> **Try It Yourself (20 mins):** Paint a plain sphere three times without changing its **color**: once as polished stone, once as dry clay, once as a wet frog. You may only change roughness (and add small variations to it).

### 23. Lighting and Rendering a Sculpture

Light is a sculptor's lie detector *and* sales department. You'll use it both ways.

#### Lighting for Work

![Four egg shapes: a clean one and a lumpy one lit from the camera, then the same two lit from the side, where the lumps show clearly as dark and light patches](figures/fig_raking_light.svg)

*Figure 9. The same two surfaces under two lights. Front light flatters; side light tells the truth.*

- **Raking light** comes from far to one side and turns every bump into a shadow. Rotate your light (three-finger drag in Nomad) around the model every few minutes. Lumps you couldn't see will jump out.
- **MatCap** mode bakes light and material into one image. It's fast and clear, so use it for sculpting. A plain gray or red-clay matcap shows form best. Shiny ones hide a multitude of sins.
- **Swap the light, flip the view.** A face that only works with one light and one angle isn't finished.

#### Lighting for Show

**Three-point lighting** has been the default for a century because it works:

1. **Key light:** the main one. Put it above and to one side, about 45 degrees. It decides the mood.
2. **Fill light:** soft and dim, from the opposite side. It lifts the shadows without erasing them.
3. **Rim light:** behind the subject, aimed at its edge. It separates the head from the background and shows off the silhouette.

Start with the key alone. If it doesn't look good with one light, more lights won't save it. Nomad allows **four lights** on mobile and **six** on desktop, plus an **environment** image that lights the scene from all around. Turn the environment's **Exposure** down so your key light can do its job.

#### Render Settings That Matter

In Nomad, switch to **Lit (PBR)**, then open **Post Process**:

- **Ambient Occlusion** darkens creases and makes parts feel attached.
- **Tone Mapping** keeps bright areas from blowing out.
- **Depth of Field**, a *little*, focuses attention on the eyes.
- **Bloom, vignette, chromatic aberration, grain:** salt. One pinch, or none.

For skin and wax, the **Subsurface** material lets light glow through thin parts such as ears. It needs a real light in the scene, ideally from behind.

For the camera, use a **narrow field of view** (a longer lens). A wide one bulges the nose and shrinks the ears. The same applies while sculpting: a low field of view is best for judging proportion. Then go to **Files > Render**, choose a size, and use **Export**. Save the project first.

*(The Pro Enough Guide to Digital Photography covers lenses and light in depth, and nearly all of it applies here.)*

> **Try It Yourself (15 mins):** Take any finished sculpt and render it three times with **one light only**: from above and to the side, from directly below, and from behind. Give each one a film title.

## Part 4: Running Project, "The Mosk"

### 24. The Brief, the References and the Plan

Time to make something real. Over eight sections you'll sculpt **the Mosk**: a heavy-browed, short-muzzled bog dweller with backswept ringed horns, drooping ears and the expression of someone whose quiet morning has just been interrupted.

![The finished Mosk bust in clay and in paint, seen from the front, three-quarter, side and back](figures/fig_bust_turnaround.svg)

*Figure 10. The target. This version was built with code so that every number in this guide could be measured. Yours will be hand-sculpted and should look different, and better.*

> [!NOTE]
> **How this project was made, honestly.** The pictures and measurements come from a computed model in this guide's `code/` folder, not from screenshots of an app. The Nomad steps follow the official manual, and the Blender steps follow Blender's. The print checks were run on the computed model's files; no physical print has been made. If an app has moved a button since, trust the app.

#### Write a One-Sentence Brief

Ours is: *"A grumpy old bog creature, head and shoulders, on a small round plinth, 100 mm tall, printable."* A brief does three jobs: it gives you an attitude to sculpt, it tells you when you're done, and it stops you from adding wings at midnight.

#### Collect References

Gather eight to twelve pictures before you touch clay:

- **Structure:** goat and bovine skulls from the side, to see how horns meet bone.
- **Features:** toad skin, drooping ears, old human brows.
- **Attitude:** two or three grumpy faces, human or otherwise.
- **Light:** one photo of a real sculpture lit the way you'd like yours to be.

Photos you take yourself are the best kind (Section 37 covers what you may use). In Nomad, **Background > Reference Image** puts a picture behind the model, and **Overlay** lays it over the top. A second device propped up beside you works just as well.

#### The Plan

```mermaid
flowchart LR
    A["Block out"] --> B["Primary forms"]
    B --> C["Secondary forms"]
    C --> D["Detail"]
    D --> E["Paint"]
    E --> F["Render"]
    D --> G["Print check"]
```

| Section | Stage | Resolution | Suggested time |
|---|---|---|---|
| 25 | Blockout from primitives | Very low | 30 min |
| 26 | Fuse, then primary forms | Low voxel | 45 min |
| 27 | Face and secondary forms | Medium voxel | 90 min |
| 28 | Horns, ears and asymmetry | Medium | 45 min |
| 29 | Surface detail | Multires | 45 min |
| 30 | Paint and portrait | High | 60 min |
| 31 | Print check | Decimated copy | 30 min |

The times are a suggestion for a first attempt, spread over several evenings. Twice as long is normal.

> **Checkpoint 1:** You have a one-sentence brief, a folder of references and a project saved as `mosk_01`.

> **Try It Yourself (15 mins):** If you'd like your own creature instead, write its brief now: one attitude, one habitat, one main animal, one size. Every later step still works.

### 25. Block Out the Big Masses

We're building a snowman with ambitions. Every part stays a **separate object** so you can move it.

#### Steps in Nomad

1. Start a new project. Use the default sphere as the **head**. Check that symmetry is on.
2. With the **Gizmo**, scale the head to an egg that's slightly longer front to back than it is wide.
3. **Scene > Add... > Quad Sphere** for the **muzzle**. Squash it, then push it forward and down so it overlaps the lower half of the face. Keep it short. A long muzzle says "horse"; a short one says "grump."
4. Add a **cylinder** or a stretched sphere for the **neck**. Make it thick, and lean it so that the head juts *forward* of the shoulders. That lean is most of the attitude.
5. Add a wide, flattened sphere for the **shoulders**.
6. Add a **Tube** for one **horn**: start at the upper side of the head, sweep up, out and back, then let it hook down. Taper the radius toward the tip.
7. Put the horn under a **Mirror repeater**, so the other side follows.
8. Add a flattened, stretched sphere for one **ear**, angled down. Mirror it as well.
9. Add a **cylinder** for the **plinth**.
10. Validate the primitives once their proportions are right. Leave the horn tube live for now.

In Blender: the same parts with **Shift+A**, a **Mirror modifier** for the horn and ear, and a **curve** with a bevel depth for the horn.

#### Look, Don't Fiddle

Now switch to the silhouette view from Section 15. This is where you spend your time, because changes are nearly free. Try three versions, as in Figure 4:

- Horns wider and lower, neck shorter.
- Horns taller and closer together, neck longer.
- Something in between.

Pick the one you'd recognize across a room. In our version, the horns take up a good third of the total height, the brow is the widest part of the face, and the neck is nearly as wide as the head.

> [!TIP]
> **Judge at thumbnail size.** Pinch until the model is about as big as a coin. If the attitude survives, move on. If it doesn't, no wrinkle will save it.

> **Checkpoint 2:** Seven or so separate parts, a clear silhouette from the front *and* the side, and the head leaning forward. No eyes yet. Save as `mosk_02`.

### 26. Fuse the Clay and Set the Primary Forms

Now the parts become one lump of clay.

#### Fuse

1. Clone the head, muzzle, neck and shoulders, and hide the originals as a backup.
2. Select the four clones (the select icons in the Scene list) and do a **voxel merge** at a **low** resolution. You want a few thousand faces, few enough that you can see them in wireframe.
3. **Leave the horns, ears and plinth separate.** Thin parts get chewed up by a coarse grid, and separate horns are easier to detail and to print.

#### Shape

Use three tools only: **Move**, **Clay** and **Smooth**, all with big radii.

- **Fill the seams.** Clay across the head-neck and muzzle-face joins, then smooth lightly.
- **Flatten the sides of the head.** One or two passes of **Flatten** on each temple. It should stop looking like a ball.
- **Bring the brow forward.** Add a broad shelf of clay across the forehead. On the Mosk, the brow overhangs everything.
- **Hollow the sockets.** With Clay's **Sub**, dig two wide, shallow bowls beneath the brow.
- **Give the neck a front and a back.** The throat dips in under the jaw, and the back of the neck runs in one long curve from skull to shoulders.
- **Cut the shoulders.** A bust needs a deliberate edge. Use **Trim** from an orthographic front view to finish the lower chest with a clean curve.

Every time the mesh stretches, remesh at the same resolution. Do it ten times if you like; it's cheap at this stage.

#### The Turn-Around Habit

Set yourself a rule: **after every five or six strokes, rotate.** Beginners sculpt a lovely front view, turn the model and discover a pancake. Look at it from above and from below too. The top view shows whether the brow curves around the head or runs across it like a shelf.

> **Checkpoint 3:** Compare yours with the first panel of Figure 3. You should have a head you'd recognize as *your* creature, with no features at all. Under a raking light the big masses read clearly and flow into each other. Save as `mosk_03`.

### 27. Eyes, Brow, Muzzle: The Secondary Forms

This is the stage where it starts looking back at you.

#### Resolution

Voxel remesh a step finer, to somewhere around 20,000 to 50,000 faces. You need enough points to make a lid, but not enough to make a pore.

#### Eyes First

1. Add a **UV Sphere** for an eye, with its pole facing forward. Mirror it. Set it *into* the socket, so that only about a third shows.
2. On the head, build the **upper lid** with Clay, wrapping it over the eyeball like a hood. The Mosk's lids are heavy and cover the top of the iris. That's where "unimpressed" comes from.
3. Build the **lower lid**: a thinner band with a slight bag beneath it.
4. Use **Crease** to define where lid meets eyeball, and again for the fold above the upper lid.
5. Tuck the inner corners slightly lower than the outer ones.

Because the eyeballs are separate objects, you can move them back and forth until the look is right. Keep them separate until the end.

#### Brow, Nose, Mouth

- **Brow:** break the shelf into two masses, left and right, that dive toward the nose. Pinch a small knot of clay between them. Angling the inner ends down makes it cross; angling them up makes it worried.
- **Nose:** two nostrils on the front of the muzzle, opening outward. Dig with Clay's Sub, then add rims with a small Clay brush.
- **Mouth:** one long Crease that follows the curve of the muzzle around to the sides. Pull the corners down a little. Then use Inflate on the lower lip to push it out.
- **Cheeks:** a soft mass from beneath the eye back toward the ear, with a clear change of plane between front and side.
- **Chin and jaw:** find the underside. The jaw should end in a definite edge before the throat.

#### Clean Between Forms

Now go around with **Polish** or a light **Planar** and restore the planes your Clay strokes muddied. Resist Smooth. When the forms are working, you should be able to name each one: brow, lid, cheek, muzzle, lip, chin.

> **Checkpoint 4:** It has an expression you can describe in one word, from the front *and* from three-quarter view. Compare the middle panel of Figure 3. If the expression disappears when you change the light, the forms are too shallow. Save as `mosk_04`.

> **Try It Yourself (10 mins):** Clone the head twice. Using only Move on the brows and mouth corners, make one copy *worried* and the other *smug*. Then decide whether grumpy was really the right choice.

### 28. Horns, Ears and Breaking the Symmetry

#### Horns

Validate the horn tube and remesh it to a similar density as the head.

1. **Check the root.** Horns grow from the skull, not out of the skin. Add a swollen collar of clay on the *head* where each horn emerges, so that it looks pushed up from beneath.
2. **Flatten one side** slightly. A cross-section that isn't a perfect circle looks far more natural.
3. **Add rings.** Use Crease around the horn at uneven intervals, closer together near the root and further apart toward the tip. The Layer brush can then raise the bands between them.
4. **Fade the rings out** before the tip, and polish the last quarter smooth, as if it had been rubbed on trees.

#### Ears

Each ear is a leaf with a fold. Dig the inside with Clay's Sub, leaving a rim, then use Move to curl one edge. Thicken it with **Inflate** if you plan to print: a paper-thin ear looks great on screen and snaps off in real life. At 100 mm tall, aim for ears at least 1.5 to 2 mm thick.

#### Now Break It

Up to here, symmetry has been on. Make a copy of the project, then:

- Turn the horns' mirror repeater into real objects: **Validate** it, then choose **Un-instance** so the two horns no longer copy each other. Then **chip one horn tip** with Trim.
- **Tilt the head** a few degrees. Mask the shoulders, blur the edge at the neck, and rotate with the Gizmo. Turn it, too: heads look livelier when they don't face straight ahead.
- Turn **Sym** off and raise one brow a little. Pull one mouth corner further than the other.
- Nick an ear.

Four or five small changes are plenty. You're suggesting a life, not a car accident.

> [!CAUTION]
> **Tilting ends symmetrical work.** After you rotate the head, the mirror plane no longer runs down its nose. Finish everything that has to match, *then* tilt, and keep `mosk_04` in case you change your mind.

> **Checkpoint 5:** Cover the left half of the screen with your hand, then the right. The two halves should look like the same creature on slightly different days. Save as `mosk_05`.

### 29. Skin, Wrinkles and Knowing When to Stop

#### Set Up

1. Voxel remesh one last time at a resolution that holds everything you've made.
2. Subdivide with **Multiresolution** once or twice. Several hundred thousand faces is plenty for a bust like this.
3. Add layers: `wrinkles`, `warts`, `skin`.

#### In This Order

- **Wrinkles** go where skin folds: across the forehead, between the brows, at the outer corners of the eyes, around the muzzle. Use Crease lightly, then swell the skin *between* the lines with a small Clay or Inflate stroke. A wrinkle is a pair of soft hills with a line where they meet, not a scratch.
- **Vary them.** One deep, two medium, several faint. None parallel, none evenly spaced.
- **Warts and bumps** cluster. Place a big one, two medium ones near it, a few tiny ones around those. Put clusters on the brow and jaw, and leave the cheeks alone.
- **Skin texture** comes last, with an alpha at low intensity, on its own layer. Fade it near the eyes.

#### Set the Detail Scale by Final Size

Ask how big the thing will be *in the real world*. On a 100 mm print, a wrinkle that's 0.3 mm deep is subtle, and one that's 0.05 mm deep is roughly the thickness of a single resin layer and may vanish. For small prints, **exaggerate depth by half again** and drop the finest texture completely. For a close-up render, the reverse is true.

#### When to Stop

Work through these. If three are true, put the pencil down:

- You've started adding detail to the back of the neck because the face is done.
- You're fixing things you can only see when zoomed all the way in.
- Turning off the `skin` layer makes it look *better*.
- You can't name what the next stroke is for.

> **Checkpoint 6:** Turn all detail layers off, then on. The sculpt should look good both ways: the layers should make it *older*, not make it *work*. Compare the last panel of Figure 3. Save as `mosk_06`.

> **Try It Yourself (5 mins):** Slide each detail layer to 50% and take a screenshot, then to 100% and take another. Look at both at thumbnail size tomorrow morning. Most people pick a value under 80%.

### 30. Paint It and Take Its Portrait

#### Paint

We'll follow the recipe from Section 22. Switch **Shading** to **Lit (PBR)** and make a paint layer for each step.

1. **Base:** slate blue for the skin, warm tan for the horns, a dark charcoal for the plinth. Use **Paint all** on each object. Roughness around the middle for skin, metalness at zero.
2. **Zones:** a paler, grayer muzzle; a darker crown and back of the neck; soft edges.
3. **Recesses:** Mask with **Cavity**, then darken the creases, the horn rings and the sockets with a deep, cool blue.
4. **High points:** a lighter version of the base on brow, cheekbones and wart tops. Tan, lightened, on the horn ridges.
5. **Accents:** orange irises, black pupils, and very low roughness on the eyes and nostrils so they look wet. Everything else stays fairly dry.

Blue against orange isn't an accident. The pair stays distinct for most kinds of color vision, and the eyes are the only saturated orange on the model, so that's where you look.

#### Portrait

1. **Background:** something plain, mid-dark, and different in value from the horns.
2. **Camera:** a narrow field of view. Set it slightly *below* eye level so that the creature looks down on you, and save the view.
3. **Key light** above and to the left. Rotate it until the brow throws a shadow into the sockets *but* both eyes still catch a tiny highlight. That highlight is the difference between alive and taxidermy.
4. **Fill** at a fraction of the key's strength.
5. **Rim** from behind, on the opposite side, to pick out the horn's edge.
6. Turn on **Ambient Occlusion** and **Tone Mapping**. Consider a hint of **Depth of Field**, focused on the nearer eye.
7. Save the project. Then **Files > Render**, choose a size and **Export**.

Render one clay version too. A plain, well-lit gray render is what other sculptors want to see, and it hides nothing.

> **Checkpoint 7:** Two images, one painted and one clay. Look at them on your phone at arm's length. Your eye should go to the creature's eyes first. Save as `mosk_07`.

### 31. Print Check: From Screen to Solid

A mesh that renders beautifully can still be unprintable. Renders only care about the outside; printers care about *everything*. Let's get the Mosk ready. Section 34 explains the principles in full.

#### Make a Print Copy

1. Work on a copy, `mosk_print`.
2. **Merge layers** in the Layers menu, at the strengths you like. STL files can't carry layers.
3. **Decide what's one piece.** We'll fuse head, eyes, ears, horns and plinth into one solid with a **voxel merge** at a fine resolution. (If you'd rather print the horns separately, skip them here and see Section 34 for keys.)
4. **Decimate** the copy. Watch the detail and stop before it changes.
5. **Export an STL** from the Files menu.

#### Let a Script Look It Over

This guide's repo includes a small checker that runs in Blender without opening its window. It never changes your file. Here `blender` stands for however you start Blender from a terminal; on a Mac that's usually `/Applications/Blender.app/Contents/MacOS/Blender`.

```bash
blender --background --factory-startup \
  --python code/check_print_ready.py -- mosk_print.stl --height 100 --min-wall 1.0
```

Real output for the guide's own solid model:

```text
PRINT CHECK  mosk_solid.stl
  size        77.5 x 64.2 x 100.0 mm
  triangles   166,448
  watertight  yes
  shells      1 outer, 0 sealed inside
  volume      113.7 mL of material, 184 cm2 of surface
  thickness   1% of surface under 2.75 mm, 5% under 3.64 mm, median 37.76 mm
  [WARN] 2 sliver faces with almost no area
  RESULT      READY (read the warnings)
```

And here's a copy we damaged on purpose:

```text
PRINT CHECK  mosk_broken.stl
  size        77.5 x 64.2 x 100.0 mm
  triangles   165,428
  watertight  NO
  shells      1 outer, 0 sealed inside
  [FAIL] 112 open edges: the surface has holes
  [FAIL] 28 edges where neighboring faces point opposite ways
  [WARN] 3 sliver faces with almost no area
  RESULT      NEEDS WORK
```

Reading it:

- **Watertight** means there are no holes in the skin. It must say yes.
- **Outer shells** should be 1 for a one-piece print. More than one means loose or merely overlapping parts.
- **Sealed inside** should be 0. A sealed cavity traps liquid resin.
- **Thickness** is an estimate from sample rays. The 1% figure tells you about your thinnest spots.
- **Sliver faces** are tiny and usually harmless. Slicers cope.

The checker earned its keep while this guide was being written: the first version of our sample was wound inside out, and the first hollow version had sealed pockets that the drain holes missed. Neither showed in a render.

#### Solid or Hollow?

![Cutaway drawings of the bust, solid at 113.7 milliliters and hollow at 52.8 milliliters with a 2.5 mm wall and vent and drain holes in the base, beside a tapered key fitting into a socket with a small gap](figures/fig_print_section.svg)

*Figure 11. The bust cut down the middle, and a keyed joint for separate parts. The hollow version needs holes so resin can get out.*

For **filament printing,** leave the model solid and let the slicer's infill do the hollowing. For **resin,** a solid lump this big wastes material and pulls hard on the film. Our hollow version, with a 2.5 mm wall and two 4 mm holes in the base, uses 52.8 mL instead of 113.7 mL, about 54% less.

#### Size Changes Everything

The same file at three heights:

| Height | Material (solid) | Thinnest 1% of surface is under |
|---|---|---|
| 100 mm | 113.7 mL | 2.75 mm |
| 40 mm | 7.3 mL | 1.10 mm |
| 25 mm | 1.8 mL | 0.69 mm |

At 25 mm, the checker warns that about 6% of the surface is thinner than 1 mm. Same sculpture, new problem: the ears and horn tips need thickening for a miniature. **Scale isn't a printing setting. It's a design decision.**

Finally, open the file in your slicer, confirm the height reads 100 mm, orient it, and check the layer preview.

> **Checkpoint 8:** A watertight file at a known height, a preview you've scrolled through layer by layer, and a creature with a name. That's a finished piece. Show somebody.

> **Try It Yourself (10 mins):** (a) Volume scales with the *cube* of height. If the bust is 113.7 mL at 100 mm, predict the volume at 150 mm. (b) If an ear is 2.0 mm thick at 100 mm tall, how thick is it at 28 mm? Is that enough for a resin minimum of 1.0 mm? (c) How much must you thicken it at full scale to fix that?

## Part 5: Into the Real World

### 32. Retopology: When You Need a Cleaner Mesh

Your finished sculpt might have a million faces scattered in no particular order. For a still image or a 3D print, **that's completely fine.** You can skip this section and nobody will ever know.

**Retopology** means building a new, lighter, tidier mesh that follows the same shape. You need it when the model has to *move*, run in a game, or be edited by someone with polygon tools.

```mermaid
flowchart LR
    A["Where is it going?"] --> B["3D printer"]
    A --> C["Still render"]
    A --> D["Game, app or web"]
    A --> E["Animated character"]
    B --> F["Decimate. No retopology."]
    C --> G["Use as is, or decimate"]
    D --> H["Automatic quad remesh or decimation, then bake"]
    E --> I["Retopologize by hand, at least the face and joints"]
```

#### Decimation Isn't Retopology

**Decimation** removes triangles where the surface is flat and keeps them where it's detailed. The result is light and accurate but messy, with no flow. It's perfect for printing. It's also shockingly efficient:

![Line chart comparing decimation and voxel remeshing: at the same triangle count decimation keeps the surface more than ten times closer to the original](figures/fig_decimation.svg)

*Figure 12. Measured on the 100 mm bust in Blender: how far 99% of the original surface sits from the simplified one. Lower is better. Both axes are logarithmic.*

Cutting the bust from 166,854 triangles to a tenth of that moved 99% of the surface by less than 0.06 mm. That's about one thin resin layer. In Nomad it's **Topology > Decimate**; in Blender it's the **Decimate modifier**.

#### Automatic Quad Remeshing

An automatic remesher lays fresh, mostly even quads across the shape. Nomad's **Topology > Quad Remesh** tab offers free methods (**AutoRemesher**, **Instant Mesh** and **QuadriFlow**) and Exoside's paid **Quad Remesher**, which is available on iOS and desktop. Blender includes **QuadriFlow Remesh**.

You can help an automatic remesher a lot:

- Work on a **clone**, already cleaned up and watertight.
- Ask for a sensible target. A few thousand quads is a good first try for a creature bust.
- Assign **face groups** to the regions you care about; Nomad's manual suggests them for defining your ideal quad flow. With Quad Remesher you can also draw guide curves and paint where you want more density.
- Try two targets and compare the wireframes.

Automatic results are great for static props, sculpting bases and background characters. They often fail where a face must deform, because the software doesn't know that a mouth opens.

#### Manual Retopology

For an animated face you draw the new mesh over the sculpt yourself, snapping each point to the surface. In Blender, create a new mesh object, turn on **snapping to faces**, and build strips of quads.

The rules, in order of importance:

1. **Loops around holes that open:** concentric rings around each eye and the mouth.
2. **At least three loops across every joint** that bends: elbow, knee, knuckle.
3. **Even, squarish quads** where the skin stretches.
4. **Put five-sided meeting points** (*poles*) where nothing bends.

*(The Pro Enough Guide to 3D Modeling explains loops, poles and edge flow in detail.)* Budget a few evenings for your first head. It's closer to knitting than to sculpting, and many people find it oddly relaxing.

> **Try It Yourself (15 mins):** Clone the Mosk's head. Decimate one copy to about 5,000 triangles and quad remesh another to about 2,500 quads (which is also about 5,000 triangles). Compare them shaded, then in wireframe. Which looks better? Which would you rather sculpt on? (b) If a head has 1,200,000 triangles and your game allows 6,000, what percentage are you keeping?

### 33. UVs, Baking and the Hand-Off to Blender

You have a light mesh with none of the wrinkles, and a heavy one with all of them. **Baking** copies the look of the heavy one onto the light one as images.

#### The Idea in Three Steps

1. **UV unwrap:** cut the light mesh's skin along seams and lay it flat, like peeling an orange. Now every point on the surface has an address on a square picture.
2. **Bake:** for each spot in the picture, look up the matching spot on the heavy sculpt and record what's there.
3. **Apply:** plug the images into the material.

The most useful image is the **normal map**. It stores which way the surface *faces*, so light behaves as if the wrinkle were there. It doesn't change the outline. That's why the silhouette has to be right in the light mesh itself. *(The Pro Enough Guide to 3D Math & Transformations covers what a normal is, and Modern GPU Design covers what happens to your triangles next.)*

| Map | Stores | Notes |
|---|---|---|
| **Normal** | Surface direction | Fakes detail in the light |
| **Displacement** | Actual height | Moves geometry; needs a dense mesh |
| **Color** | Your paint | Comes from the vertex paint |
| **Roughness, metalness** | Your PBR paint | Load as "Non-Color" data in Blender |
| **Ambient occlusion** | How enclosed a spot is | Adds subtle dirt and depth |

#### Baking Inside Nomad

Nomad can do the whole thing under **Topology**:

1. Clone the sculpt, then decimate or quad remesh the clone. That's the low-res version.
2. With the low-res one selected, use the **UV Unwrap** tab. **BFF** makes few cuts with more stretching; **UVAtlas** makes more pieces with less stretching. Both can use face groups to decide where the cuts go.
3. Select both objects, with the **low-res one as the main selection**, since it's the target.
4. In the **Bake** tab under **Bake → Texture**, choose a resolution (2048 is a sensible start), pick the maps, and bake **From high-res**.
5. Hide the heavy one and check the result under a moving light.

#### Handing Off to Blender

1. In Nomad, export as **glTF**. It's the friendliest choice, because it carries objects, vertex color, materials and textures. Decimate first if the file is huge.
2. In Blender, **File > Import > glTF 2.0**.
3. Check the **scale**. Files from sculpting apps often arrive with arbitrary sizes. Set the dimensions you want, then apply the scale with **Ctrl+A > Scale**.
4. To bake there instead, use the **Cycles** render engine, select the heavy object, then Shift-select the light one last, turn on **Selected to Active** in the **Bake** panel, choose **Normal**, and set a small **Extrusion**. The light object's material needs an Image Texture node, selected, holding a blank image.

Nomad also has a live **Link** feature with a Blender add-on, so the two can share a scene over your network. See the manual's Files page for the setup.

#### When the Bake Looks Wrong

- **Black or skewed patches:** the two meshes don't overlap well, or the search distance is too small. Increase the extrusion slightly.
- **Another part's detail appears where it shouldn't:** the distance is too large. Bake pieces separately.
- **Dents where bumps should be:** the normal map's green channel is reversed. Programs disagree about which way is up. Look for a "flip green" or "DirectX/OpenGL" switch.
- **Visible seams:** move the cuts to hidden places (behind ears, under arms), and give the islands more padding.

> **Try It Yourself (5 mins):** A 2048 × 2048 texture is wrapped over a head. (a) How many pixels does it have? (b) If only 70% of the square is covered by UV islands, how many of those pixels do any work? (c) Name one thing on the Mosk that a normal map could *not* fake.

### 34. Preparing a Sculpt for 3D Printing

You met the checklist in Section 31. Here's the reasoning, so you can handle models that aren't the Mosk. *(The Pro Enough Guide to 3D Printing & CAD covers printers, slicing and supports.)*

#### 1. Watertight, and One Skin

The slicer must be able to tell inside from outside. Three things break that: **holes**, **flipped faces** and **overlapping shells**. A fine **voxel remesh** fixes all three at once, because it only cares about the outer boundary. That makes it the sculptor's best print-prep tool. In Blender, the free **3D Print Toolbox** extension can also check for problems.

Many slicers can cope with overlapping shells. Hollowing tools cope far less well, so fuse first.

#### 2. Thick Enough

| Part | Resin starting point | Filament starting point (0.4 mm nozzle) |
|---|---|---|
| Supported decorative wall | 0.8–1.0 mm | About 1.2 mm (three lines) |
| Free-standing thin part, such as an ear | 1.2–1.5 mm or more | 2 mm or more |
| Hollow model's outer wall | 2.0–2.5 mm | Let the slicer do it |

Your printer's and resin's own documentation wins over this table. Nomad's voxel remesher has a **Thicken thin parts** option, but a thoughtful pass with **Inflate** looks better.

#### 3. Hollow, for Resin

- Hollow anything chunkier than about 10 mm.
- Give it **at least two holes** of 3–4 mm or more: one near the build plate to let air in, one at the opposite low point to let resin out.
- Leave **no sealed pockets**. Trapped resin can leak or crack the print weeks later.
- Put holes where they won't show: the base first, then somewhere hidden, such as behind a horn or under the jaw. Which end is "low" depends on how the model sits on the printer, so choose the orientation before you place them.

Most resin slicers can hollow and punch holes for you, and it's usually easier there than in a sculpting app.

#### 4. Cut into Parts with Keys

Split a model if it won't fit, if supports would scar the face, or if you want to paint parts separately. **Cut where a line already exists:** a collar, a horn root, a belt.

A **key** is a peg on one part that fits a socket in the other. Good keys are **tapered**, so they slide in, and **not round**, so they fit only one way.

1. Split the model with a flat cut.
2. Model the key as a tapered block.
3. Unite it with one part.
4. Make a slightly larger copy and **subtract** it from the other.

Leave about **0.2–0.3 mm of gap per side** for filament, and **0.15–0.20 mm** for well-tuned resin, for a sliding fit you'll glue. Print a tiny test of just the joint first.

#### 5. Real Size

STL and OBJ files store numbers without units, and slicers normally read them as millimeters. A sculpt that's "2 units" tall arrives as a 2 mm speck. Just set the height in the slicer, or set it with the **Dimension** fields in Nomad's **Transform** menu. Then **re-check the thickness**, because everything scaled together.

#### 6. Decimate Last

Millions of triangles make slicers crawl and don't print any better. Aim for a file where the simplification error is well below your layer height. For a 100 mm bust, 100,000–300,000 triangles is comfortable.

> [!WARNING]
> **Uncured resin is a chemical, not a craft supply.** Wear nitrile gloves and eye protection, ventilate the room, keep it off your skin, and never pour it down a drain. Follow the safety sheet for your specific resin.

> **Try It Yourself (10 mins):** You want a 160 mm version of a bust that was designed at 80 mm with a 1.2 mm thick ear and used 40 mL of resin. (a) How thick is the ear now? (b) How much resin, if it's solid both times? (c) You hollowed the 80 mm version with a 2 mm wall *before* scaling. How thick is the wall now, and is that a problem?

### 35. Exporting: Which File for Which Job

| Going to | Use | Why |
|---|---|---|
| Back into Nomad later | **Nomad's own format** | Keeps layers, objects, paint, everything |
| A slicer | **STL** | Universal. Shape only: no color, layers or separate objects |
| Blender, web or a game engine | **glTF / GLB** | Shape, materials, textures, vertex color, hierarchy |
| Older or picky 3D programs | **OBJ** or **FBX** | Wide support |
| Color-print services and scan tools | **PLY** or **OBJ** | Can carry per-vertex color; ask the service what it wants |
| Apple's AR tools and film pipelines | **USD** | Increasingly the standard scene format |

Before you export, run this quick list:

- **Save the project first.** An export is a photograph of your work, not a backup.
- **Merge or check layers.** What you see is what you'll get.
- **Unhide what you want** and hide what you don't. Nomad lets you export **All**, **Visible** or **Selected**.
- **Decimate** if the receiver can't handle millions of polygons.
- **Name it well:** `mosk_print_100mm_v3.stl` will still make sense in March.
- **Open the exported file somewhere else.** Until another program has opened it, you don't know whether it worked.

#### Sharing Files with People

If you post a model for others, say what it's for, its intended height, whether it's supported or hollowed, and what license applies. Add a plain gray render. If the file is meant for printing and you haven't printed it, say so. People will forgive an untested file, but not a surprise.

> **Try It Yourself (3 mins):** Choose a format for each: (a) a friend will 3D print it, (b) you'll keep sculpting next week, (c) it goes on a website as a spinning model with paint, (d) you want to move three painted objects to Blender in one file.

### 36. A Practice Plan and Critique That Helps

You get better at sculpting by finishing many small things and having them looked at. One heroic sculpt a year won't do it.

#### Eight Weeks, About Four Hours a Week

| Week | Focus | Make |
|---|---|---|
| 1 | Navigation and Move | Ten 10-minute animal heads, no detail |
| 2 | Planes | Three faceted heads |
| 3 | Skull | Two skulls from reference |
| 4 | Features | Three eyes, three noses, three mouths, three ears |
| 5 | A whole head | One realistic study, about four hours |
| 6 | Hands | Three hands in different poses |
| 7 | Style | One head in three styles |
| 8 | Finish | One small original, painted, rendered and shared |

**Speed sculpts** are your push-ups: fifteen minutes, one subject, then stop. Keep every one in a dated folder. When you feel you're not improving, open week 1.

#### Studies vs. Originals

A **study** copies something real to learn from it. An **original** uses what you learned. You need both. All studies makes you a scanner; all originals means repeating your own mistakes with confidence. Two studies for each original is a good rhythm.

#### Checking Your Own Work

- **Mirror it.** Flip the reference and the screenshot. Errors you'd grown used to jump out.
- **Overlay it.** Put a screenshot over the reference at half opacity.
- **Turn it upside down.**
- **Sleep on it.**

#### Asking for Critique

"What do you think?" gets you "Cool!" Try this instead: *"I'm going for a tired old goblin. Does the face read as tired from the three-quarter view? The cheeks feel wrong, and I can't tell why."*

Post **three clay views** (front, side, three-quarter), your reference, and one specific question. Nomad has an active forum and a Discord, and Blender and ZBrush each have big communities.

When you give critique, name something that works, name **one** thing with the biggest payoff, and suggest a fix. "The eyes are above the halfway line; try dropping them" is a gift. "Anatomy's off" isn't.

And when someone's note stings, wait a day. They may be wrong about the fix, but they're usually right that something's bothering them.

> **Try It Yourself (10 mins):** Take your oldest sculpt and write its critique as if a kind stranger had made it: one strength, one priority fix, one suggestion. Then spend ten minutes doing the fix.

### 37. References, Rights and Respect

Sculpting involves looking hard at people, animals and other people's art. A few habits keep that decent and legal. This is general information, not legal advice, and laws vary by country.

#### Photos of People

- **Shoot your own** where you can. Ask permission, say what it's for, and be willing to delete.
- **Buy or download reference packs made for artists,** and read the license. Good packs state that the models are adults who consented to this use.
- For recognizable people in work you'll sell or advertise, you may need a **model release**, which is written permission to use their likeness.
- **Don't sculpt real people into sexual or humiliating work without their consent.** It hurts people, and in a growing number of places it's illegal. Nothing sexual involving minors, ever, in any style.
- Medical and forensic images show real patients. Prefer teaching models and open anatomy resources.

#### Copyrighted Characters

Fan art is a beloved tradition with an awkward legal footing. In the United States, the right to make **derivative works** belongs to the copyright owner. Some owners welcome fan work, some tolerate it, and some send letters. Practicing privately is a very different thing from **selling prints or files**. If you want to sell, make originals or get a license. "I changed 20%" isn't a legal rule; it's a rumor.

Copying another *sculptor's* work to learn is an old and honorable practice. Say so when you post it: "study after," with their name.

#### Scans and Shared Models

- **Check the license every time.** **CC0** means no restrictions. **CC BY** requires credit. **NC** forbids commercial use. **ND** forbids changes. **SA** means your version must carry the same license.
- The **Smithsonian's Open Access** collection includes 3D scans released as CC0, with skulls among them. Superb practice material.
- A scan of a *person* also involves their privacy, whatever the file license says.
- Some objects are sacred, funerary or taken without consent. "I'm allowed to" and "I should" are different questions.

#### Bodies and Cultures

Reference a *range* of bodies: old, young, fat, thin, disabled, from everywhere. Your work becomes more accurate and more interesting. If you borrow from a living culture for a character, learn what the thing means first, and don't make a real group's features shorthand for "monster."

#### AI-Generated Reference and Meshes

Image generators produce confident anatomy with the wrong number of teeth, so don't learn anatomy from them. Text-to-3D tools can produce a rough mesh, which you'll usually need to remesh and re-sculpt. Check the tool's terms on ownership and commercial use, and tell people when it matters. *(The Pro Enough Guide to Creating with AI covers this ground thoroughly.)*

> **Try It Yourself (5 mins):** Decide yes, no or "need more information": (a) selling prints of a famous movie monster you sculpted from scratch, (b) selling a creature built on a CC0 bison skull scan, (c) posting a portrait study of a friend who said yes, (d) selling a remix of a model marked CC BY-NC.

### 38. My Sculpt Went Lumpy, Now What?

It happens to everyone. Lumps are the most common complaint in digital sculpting, and they have only a handful of causes. **Don't start by smoothing.** Find the cause first.

```mermaid
flowchart TD
    A["It's lumpy. Turn on the wireframe."] --> B["Are the faces uneven or stretched?"]
    B -- "yes" --> C["Voxel remesh at a lower resolution"]
    B -- "no" --> D["Is the mesh very dense for its stage?"]
    D -- "yes" --> E["Remesh coarser, or drop to a low multires level"]
    D -- "no" --> F["Brush too small or too strong?"]
    F -- "yes" --> G["Double the radius, halve the intensity"]
    F -- "no" --> H["Weak planes: restate them with Flatten or Planar"]
    C --> H
    E --> H
    G --> H
```

#### The Seven-Step Rescue

1. **Save a copy.** `mosk_lumpy`. Now you can be brave.
2. **Turn on raking light and wireframe.** Look at where the lumps are and what the mesh does there.
3. **Go coarse.** Voxel remesh to a resolution where the lumps can't exist, or drop to a low multires level.
4. **Big Smooth, once.** One or two light passes with a large radius.
5. **Restate the planes** with Flatten or Planar, using a big brush.
6. **Restate the forms** with Clay and Move. This goes much faster than the first time, because now you know where everything goes.
7. **Only then** raise the resolution again.

If a sculpt has fought you for an hour, start again with a blockout. The second one often takes a third of the time and is almost always better. That isn't failure; that's what practice looks like.

#### The Symptom Table

| Symptom | Likely cause | Fix |
|---|---|---|
| Overall "cottage cheese" surface | Small brush on a dense mesh, too early | Go coarse, then larger strokes |
| Crunchy, faceted detail | Not enough polygons | Remesh finer or subdivide |
| Stretched smears on horns or fingers | Long pull without remeshing | Voxel remesh, or use DynTopo for pulls |
| Small spikes or pimples after a remesh | Uneven points where grids meet | Smooth with **Stable smoothing** on, or a light Relax |
| Smooth does nothing | Mesh is so dense that each pass moves very little | Smooth at a lower multires level |
| Everything melts when you smooth | Mesh too coarse, or intensity too high | Lower intensity; subdivide |
| Brush digs instead of adding | **Sub** is stuck on | Tap Sub |
| Brush does nothing at all | Area is masked, a primitive isn't validated, or the wrong object is selected | Clear the mask, Validate, or tap the object |
| Only one side changes | Symmetry off, or Local/World mismatch | Check Sym and its L/W label |
| Fingers or lips fused together | Voxel grid coarser than the gap | Undo, separate them, remesh finer |
| Thin parts vanished or have holes | Voxel grid coarser than the part | Undo, thicken, or use Thicken thin parts |
| Moving one lip drags the other | The brush affects everything in its radius | Turn on **Connected topology**, or mask one |
| Dark patches, or see-through faces | Flipped or missing faces | Voxel remesh; close holes |
| App slows down or crashes | Out of memory | Decimate finished parts, hide objects, fewer multires levels |
| Paint looks blurry | Not enough vertices | Subdivide before painting |
| "It just looks wrong" | Proportion, not surface | Silhouette check, then compare with reference |

> [!TIP]
> **The last row is the big one.** When people say "lumpy," they often mean "weak planes and off proportions." No brush setting fixes that. Going back to big forms does.

> **Try It Yourself (15 mins):** Wreck something on purpose. Take a copy of any head, scribble over it with a small strong Clay brush for thirty seconds, then bring it back using the seven steps. Time yourself. It's a wonderful cure for fear.

### 39. Where to Go Next

You've blocked out, sculpted, painted, lit, checked and exported a creature. Here are some directions from here, depending on what you enjoyed.

- **You loved the faces.** Go deep on anatomy: one skull, one month, no shortcuts. Then make portraits.
- **You loved the creatures.** Study animals from life at a zoo, a farm or a museum. Fill a sketchbook.
- **You want to print.** Design a set of three miniatures at 32 mm, where every detail has to be big and brave. Then learn supports.
- **You want to make games.** Learn retopology and baking until they're boring, then pose a character with a simple rig in Blender.
- **You want a studio job.** Learn ZBrush alongside your main app, and build a portfolio of five excellent pieces, not thirty decent ones. Include clay renders and wireframes.
- **You miss touching things.** Buy a block of oil-based clay. Everything you learned works there too, and your digital work will improve.

Whatever you choose, keep the order: **big, then medium, then small.** Turn the model. Move the light. Finish things.

Buttons will move. But a brow will still be a plane that faces down a little, light will still tell the truth from the side, and somewhere a grumpy bog creature will still be waiting for its second ear.

Go make it.

## Appendix A: Cheat Sheet

### I Want to…

| Job | Nomad | Blender Sculpt Mode |
|---|---|---|
| Change proportions | **Move**, big radius | Grab (G) |
| Build mass | **Clay** | Clay Strips (C) |
| Raise a soft swelling | **Brush** | Draw (V) |
| Pull out a horn | **Drag**, or a **Tube** | Snake Hook (K), or a curve |
| Fatten a thin part | **Inflate** | Inflate/Deflate (I) |
| Cut a line | **Crease** | Crease Polish (Shift+C) |
| Sharpen an edge | **Pinch** | Pinch/Magnify (P) |
| Carve a plane | **Flatten**, **Planar**, **Polish** | Scrape/Fill (Shift+T) |
| Calm the surface | Hold **Smooth** | Hold Shift |
| Do the opposite | Hold or tap **Sub** | Hold Ctrl |
| Protect an area | **Mask** | Mask (M) |
| Invert the mask | Hold Mask, tap background | Ctrl+I |
| Clear the mask | Hold Mask, drag background | Alt+M |
| Slice off a part | **Trim** or **Split** | Box Trim, Lasso Trim |
| Rebuild an even mesh | **Voxel** | Ctrl+R (size: R) |
| Add detail levels | **Topology > Multiresolution** | Multiresolution modifier |
| Fuse objects | **Scene > Boolean... > Voxel merge** | Join (Ctrl+J), then Ctrl+R |
| Reduce triangles | **Topology > Decimate** | Decimate modifier |

### Nomad Gestures

| Gesture | Result |
|---|---|
| One finger on background | Rotate |
| Two fingers drag / pinch | Pan / zoom |
| Two-finger tap / three-finger tap | Undo / redo |
| Three-finger drag up or down | Brush radius |
| Three-finger drag sideways | Rotate lighting |
| Four-finger tap | Hide or show the interface |
| Double-tap model / background | Focus there / frame everything |

### Which Resolution Tool?

| Situation | Use | Don't use |
|---|---|---|
| Big shape still changing | Low voxel remesh | Multires |
| Joining separate parts | Voxel merge | Join alone |
| Free sketching | DynTopo | High voxel resolution |
| Fine detail on a settled form | Multires | Repeated voxel remeshing |
| 3D printing a finished sculpt | Decimate | Quad remesh |
| Animation | Manual retopology | Decimate |

### Proportions to Start From

| Measure | Starting point |
|---|---|
| Eye line | Halfway from crown to chin |
| Face thirds | Hairline to brow, brow to nose base, nose base to chin |
| Head width | About five eye-widths |
| Ear | Between brow and nose base, behind the middle |
| Adult height | About 7 to 7.5 heads |
| Heroic / stylized height | 8 or more / 3 to 5 heads |

### Print Checklist

| Check | Target |
|---|---|
| Watertight | Yes, one outer shell, no sealed pockets |
| Height | Set in millimeters, confirmed in the slicer |
| Thin free-standing parts, resin | At least 1.2–1.5 mm |
| Hollow wall, resin | 2.0–2.5 mm |
| Drain and vent | Two or more holes, 3–4 mm or larger |
| Key clearance per side | 0.2–0.3 mm filament; 0.15–0.20 mm resin |

### The Five Questions

Ask these whenever you're stuck, in this order:

1. **Silhouette:** does it work?
2. **Proportions:** what I intended?
3. **Planes:** clear under a side light?
4. **Secondary forms:** do they support the attitude?
5. **Detail:** right place, with some calm left?

## Appendix B: Glossary

### A

- **Alpha:** a grayscale image that shapes a brush stroke like a stamp.
- **Ambient Occlusion (AO):** darkening where surfaces are close together, such as creases.
- **AutoRemesher:** a free automatic quad remesher included in Nomad.
- **Asymmetry:** deliberate difference between left and right that makes a form look alive.

### B

- **Baking:** saving detail or color from one mesh into texture images for another.
- **Blender:** a free, open-source 3D suite with a full Sculpt Mode.
- **BFF (Boundary First Flattening):** a UV unwrapping method with few cuts and more stretching.
- **Blockout:** the first rough version made of simple shapes.
- **Bloom:** a glow around very bright areas in a render.
- **Boolean:** uniting, subtracting or intersecting two shapes.
- **Brief:** a short statement of what you're making and why.
- **Brush:** any tool that changes the surface along a stroke; also Nomad's standard raising tool.
- **Bust:** a sculpture of the head, neck and part of the chest.

### C

- **CAD (Computer-Aided Design):** modeling with exact dimensions.
- **Cavity mask:** a mask made automatically from the creases of a surface.
- **CC0, CC BY (Creative Commons licenses):** public terms for reuse; CC0 has no conditions, CC BY requires credit.
- **Clay:** the brush that adds mass and fills hollows as it goes.
- **Clone:** an independent copy of an object.
- **Connected topology:** an option that limits a brush to surface joined to where you started.
- **Contrapposto:** the counter-tilt of hips and shoulders when weight rests on one leg.
- **Crease:** a brush that cuts and pinches a line.
- **Cycles:** Blender's realistic renderer, also used for baking.

### D

- **Decimation:** removing triangles while keeping the shape as close as possible.
- **Depth of field:** blur in front of and behind the focused distance.
- **Derivative work:** a new work based on an existing copyrighted one.
- **Displacement map:** an image that moves the surface in or out.
- **Drag:** Nomad's brush for pulling out long shapes.
- **Drybrushing:** applying a light color to raised areas only.
- **DynTopo (Dynamic Topology):** adding and removing triangles under the brush as you work.

### E

- **Edge flow:** the way rows of faces follow a form.
- **Elastic:** a wide, soft version of the Move brush.
- **Environment light:** lighting taken from an image surrounding the scene.
- **Extract:** making a new object from a masked area.
- **Extrusion (baking):** how far outward a bake starts its search for the detailed surface.

### F

- **Face group / Face Set:** a named or colored tag on a region of polygons (Nomad / Blender).
- **Falloff:** how a brush's strength fades from center to edge.
- **FBX:** a widely supported 3D exchange format.
- **Field of view:** how wide a camera sees; narrow is better for judging faces.
- **Fill light:** a soft light that lifts shadows.
- **Flatten:** a brush that pushes the surface toward a flat plane.

### G

- **Gesture:** the overall flow of a pose.
- **Gizmo:** the on-screen handles that move, rotate and scale.
- **glTF / GLB:** a modern format for moving models with materials and textures.
- **Grab:** Blender's name for the Move brush.

### H

- **HDRI (High Dynamic Range Image):** a very wide-brightness image used to light a scene.
- **Head (unit):** the height of a figure's own head, used to measure its body.
- **Hide:** temporarily removing part of a mesh from view.
- **Hollowing:** removing the inside of a model to save material.

### I

- **Inflate:** a brush that swells a surface outward.
- **Instance:** a linked copy that changes along with its original.
- **Instant Mesh:** a free automatic remeshing method included in Nomad.
- **Intensity:** a brush's strength.

### J

- **Join:** putting several meshes in one object without fusing them.

### K

- **Key (printing):** a peg that aligns two printed parts.
- **Key light:** the main light in a scene.

### L

- **Lathe:** making a solid by spinning a profile around an axis.
- **Layer:** changes stored separately, with an adjustable strength; also a brush with a height limit.
- **Lit (PBR):** Nomad's shading mode with realistic materials and lights.
- **Local / World symmetry:** a mirror plane that belongs to the object, or to the scene.

### M

- **Mask:** protection painted on a surface so that tools ignore it.
- **MatCap (Material Capture):** an image that holds a material and its lighting; fast and clear for sculpting.
- **Mesh:** a surface made of vertices, edges and faces.
- **Metalness:** whether a PBR material is metal.
- **Mirror modifier:** Blender's live mirrored copy.
- **Model release:** written permission from a person to use their likeness.
- **Move:** Nomad's brush for grabbing and shifting an area.
- **Mudbox:** Autodesk's sculpting program, no longer sold to new subscribers.
- **Multiresolution (multires):** several detail levels stored in one mesh.

### N

- **Nomad Sculpt:** a sculpting app for tablets, phones and computers by Stéphane Ginier.
- **Normal:** the direction a surface faces.
- **Normal map:** an image that fakes detail by changing how light sees surface direction.

### O

- **OBJ:** an old, widely supported format for mesh shape.
- **Orthographic camera:** a view without perspective.

### P

- **PBR (Physically Based Rendering):** describing materials by physical properties such as roughness.
- **Pinch:** a brush that pulls the surface together.
- **Pivot:** the point an object rotates and scales around.
- **Planar:** a brush that flattens to a plane whose direction is locked.
- **Plane:** an area of a form that faces roughly one way.
- **PLY:** a mesh format that can hold vertex color.
- **Pole:** a vertex where more or fewer than four edges meet.
- **Polish:** a gentle flattening brush for cleaning surfaces.
- **Primary, secondary, tertiary forms:** big masses, features, and surface detail.
- **Primitive:** a basic starting shape such as a sphere.
- **Project (tool):** Nomad's cut that flattens the surface without changing topology.

### Q

- **Quad:** a four-sided face.
- **Quad Remesher:** a paid automatic remesher by Exoside.
- **Quad Sphere:** a sphere with evenly spread faces, good for sculpting.
- **QuadriFlow:** a free automatic quad remesher in Blender and Nomad.

### R

- **Radial symmetry:** repeating strokes around an axis.
- **Radius:** a brush's size.
- **Raking light:** light from far to one side that reveals bumps.
- **Repeater:** a Nomad object that makes live copies of another.
- **Reproject:** copying shape or paint from one mesh onto another.
- **Retopology:** building a cleaner mesh over an existing shape.
- **Rim light:** a light from behind that outlines the subject.
- **Roughness:** how matte or glossy a surface is.

### S

- **SculptGL:** a free sculpting tool that runs in a browser.
- **Shape Keys:** Blender's stored alternative shapes for a mesh.
- **Shape language:** using simple shapes to suggest character.
- **Shell:** one connected surface; also Nomad's option for giving an extraction thickness.
- **Silhouette:** the outline of a form.
- **Slicer:** software that turns a model into printer instructions.
- **Smooth:** a brush that averages neighboring points.
- **Snake Hook:** Blender's name for the Drag brush.
- **Split:** cutting an object into two objects.
- **Stamp:** Nomad's tool for placing one alpha at a time.
- **STL:** the standard shape-only file for 3D printing.
- **Sub:** Nomad's button for a tool's opposite action.
- **Subdivision:** splitting each face into four.
- **Subsurface:** light passing into a material and glowing back out.
- **Symmetry (Sym):** repeating strokes across a mirror plane.

### T

- **Tension point:** a place that holds or pulls cloth, where folds begin.
- **3D Print Toolbox:** a Blender extension that checks models for printing.
- **3DCoat:** a commercial sculpting, texturing and retopology program.
- **Tone mapping:** fitting a scene's brightness range to a screen.
- **Topology:** how a mesh's points and faces are arranged.
- **Trim:** slicing part of a mesh away and filling the cut.
- **Tube:** a pipe wrapped along an editable curve.

### U

- **Un-instance:** turning linked copies into independent objects.
- **Unlit:** a shading mode that shows color without lighting.
- **USD (Universal Scene Description):** a format for whole 3D scenes.
- **UV map:** the flattened layout that ties a mesh to a texture.
- **UV Sphere:** a sphere built like a globe, with two poles.
- **UVAtlas:** a UV unwrapping method with more pieces and less stretching.

### V

- **Validate:** Nomad's button that turns a live shape into a normal mesh.
- **VDM (Vector Displacement Map):** a stamp that can create overhanging shapes.
- **Vertex:** a single point of a mesh.
- **Vertex paint:** color stored in the mesh's points.
- **Voxel:** a tiny cube of space, a 3D pixel.
- **Voxel merge:** fusing objects by voxel remeshing them together.
- **Voxel remesh:** rebuilding a mesh evenly from a grid of cubes.

### W

- **Watertight (manifold):** having a closed surface with a clear inside and outside.
- **Wireframe:** a view that shows a mesh's edges.

### Z

- **ZBrush:** Maxon's industry-standard sculpting program for desktop and iPad.

## Appendix C: Where to Learn More

### Official Manuals

- **Nomad Sculpt manual** (`nomadsculpt.com/manual`): short, current and the final word on every button in this guide.
- **Blender manual, Sculpting & Painting** (`docs.blender.org`): complete reference for each brush and shortcut.
- **ZBrush documentation** (`help.maxon.net`): start here if you move to ZBrush.

### Communities

- **Nomad forum** (`forum.nomadsculpt.com`): friendly critique, bug answers and shared brushes, with the developer around.
- **Blender Artists** (`blenderartists.org`): a long-running forum with a busy sculpting section.

### Books

- **Anatomy for Sculptors** series, Uldis Zarins and co-authors: anatomy drawn as simple 3D forms, which is exactly what a sculptor needs.
- **Drawing the Head and Hands**, Andrew Loomis: the clearest classic method for constructing a head.
- **Constructive Anatomy**, George Bridgman: blocky, energetic bodies built from masses; old enough to be free online in the US.
- **The Artist's Complete Guide to Facial Expression**, Gary Faigin: which muscles make which feelings.
- **Figure Drawing: Design and Invention**, Michael Hampton: gesture and form that carry straight over to clay.
- **Principles of Creature Design**, Terryl Whitlatch: imaginary animals built on real anatomy.

### Free Models and Reference

- **Smithsonian 3D** (`3d.si.edu`): museum scans, many released as CC0, including skulls.
- **NIH 3D** (`3d.nih.gov`): scientific and anatomical models; check each license.
- **AnatomyTOOL** (`anatomytool.org`): open anatomy teaching material with clear licenses.
- **Poly Haven** (`polyhaven.com`): CC0 environment images for lighting your renders.

### Pro Enough Companions

- **3D Modeling:** polygons, edge flow, UVs and baking in depth.
- **3D Printing & CAD:** printers, slicing, supports and tolerances.
- **Sketching, Drawing & Painting:** gesture, value and seeing.
- **Digital Photography:** light, lenses and composition for your renders.
- **3D Math & Transformations:** what the gizmo is really doing.
- **Modern GPU Design:** what happens to your million triangles.
- **Creating with AI:** generated reference and models, and the ethics around them.

## Appendix D: Answers to the Try It Problems

Only exercises with a checkable answer are listed. For the rest, your eyes are the answer key.

**§2.** (a) Sculpt: organic and expressive. (b) CAD: it has to fit a wall and hold a load. (c) Polygon model: simple, light and built for a game. (d) Sculpt: folds and wrinkles. (e) Two tools: CAD for the stand, sculpting for the face, joined at the end.

**§9.** The sharp mask leaves an abrupt step, like a plug in a socket. The blurred mask spreads the change across the masked edge, so the two halves flow together. Sharp for separate materials, blurred for bends.

**§11.** (a) 8,000 × 4 × 4 × 4 = 512,000 faces. (b) Going from 2 mm to 0.5 mm halves the grid twice, so 6,500 × 16 = about 104,000. The measured value in the table is 105,544. (c) After the remesh, the horn's faces should be about the same size and shape as those on the ball.

**§12.** The voxel-merged duck behaves like clay, because its neck and body share one continuous skin. In the joined duck, the two skins still pass through each other, so Smooth treats each part separately and the seam never closes.

**§17.** The eye line should be close to 0.5 of the head height. (b) 180 ÷ 7.5 = 24 cm for the person. 24 ÷ 3 = 8 cm for the toy, a third of its height.

**§19.** The middle fingertip usually reaches highest, though hands vary. The knuckles do form an arc, and so do the finger joints beyond them. Curled fingertips converge toward the base of the thumb instead of staying parallel.

**§22.** Stone: low roughness overall. Clay: high roughness, nearly uniform. Wet frog: low roughness with small rougher patches, so the highlights break up. If all three look identical, check that you're in Lit (PBR) mode.

**§31.** (a) 1.5³ = 3.375, so 113.7 × 3.375 = about 384 mL. (b) 2.0 × 0.28 = 0.56 mm. No, that's below 1.0 mm. (c) You need 1.0 ÷ 0.28 = about 3.6 mm at full scale, so add roughly 1.6 mm.

**§32.** The decimated head usually looks closer to the original, because its triangles go where the detail is. The quad version is nicer to sculpt on, since its faces are even. (b) 6,000 ÷ 1,200,000 = 0.005, or 0.5%.

**§33.** (a) 2048 × 2048 = 4,194,304 pixels. (b) 70% of that is about 2.94 million. (c) Anything that changes the outline: horns, ears, the jut of the brow, a chipped horn tip.

**§34.** (a) 160 ÷ 80 = 2, so the ear is 2.4 mm. (b) 2³ = 8, so 40 × 8 = 320 mL. (c) The wall is now 4 mm. It'll print, but it wastes resin, and the drain holes have doubled too. Hollow *after* setting the final size.

**§35.** (a) STL. (b) Nomad's own format. (c) glTF, usually as a single GLB file. (d) glTF.

**§37.** (a) No, not without permission from the rights owner. (b) Yes: CC0 has no conditions, though crediting the museum is good manners. (c) Yes, for the use your friend agreed to; ask again before selling it. (d) No: NC forbids commercial use unless the creator gives you separate permission.
