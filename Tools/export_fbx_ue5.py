"""Export Blender modules as separate SM_*.fbx files for Unreal Engine 5.

Every mesh object is exported to its own file named after the object.
Objects without the SM_ prefix are renamed in the scene first, so the
object name and the .fbx name always match (UE5 naming convention).
Each object is exported from the world origin, so its Blender origin
becomes the pivot in Unreal.

Usage
  In Blender: Scripting tab -> Open this file -> Run Script.
    Exports the selected meshes (or all visible meshes if none are
    selected) to an "FBX" folder next to the .blend file.

  From the terminal (exports all visible meshes and saves the renamed .blend,
  Blender keeps the previous version as .blend1):
    /Applications/Blender.app/Contents/MacOS/Blender Modules.blend \
        --background --python Tools/export_fbx_ue5.py -- [output_dir]
"""

import os
import re
import sys

import bpy

PREFIX = "SM_"


def output_dir():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if argv:
        return os.path.abspath(argv[0])
    blend_dir = os.path.dirname(bpy.data.filepath) or os.getcwd()
    return os.path.join(blend_dir, "FBX")


def ue_name(name):
    name = re.sub(r"\.\d+$", "", name)            # drop Blender's .001 suffix
    name = re.sub(r"[^A-Za-z0-9_]+", "_", name).strip("_")
    if not name.startswith(PREFIX):
        name = PREFIX + name
    return name


def objects_to_export():
    # In the terminal the selection saved in the .blend is meaningless, so export everything.
    meshes = [] if bpy.app.background else [
        o for o in bpy.context.selected_objects if o.type == "MESH"]
    if not meshes:
        meshes = [o for o in bpy.context.view_layer.objects
                  if o.type == "MESH" and o.visible_get()]
    return meshes


def warn_transforms(obj):
    issues = []
    if any(abs(r) > 1e-4 for r in obj.rotation_euler):
        issues.append("rotation not applied")
    if any(abs(s - 1.0) > 1e-4 for s in obj.scale):
        issues.append("scale not applied")
    if issues:
        print(f"  ! {obj.name}: {', '.join(issues)} (Ctrl+A -> Rotation & Scale)")


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)

    if abs(bpy.context.scene.unit_settings.scale_length - 1.0) > 1e-6:
        print("  ! Scene unit scale is not 1.0 - modules may import at the wrong size")

    objs = objects_to_export()
    if not objs:
        print("No mesh objects to export.")
        return

    previous_selection = list(bpy.context.selected_objects)
    previous_active = bpy.context.view_layer.objects.active

    for obj in objs:
        new_name = ue_name(obj.name)
        if obj.name != new_name:
            print(f"  rename {obj.name} -> {new_name}")
            obj.name = new_name
            obj.data.name = new_name
        warn_transforms(obj)

        bpy.ops.object.select_all(action="DESELECT")
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj

        location = obj.location.copy()
        obj.location = (0.0, 0.0, 0.0)
        try:
            path = os.path.join(out, obj.name + ".fbx")
            bpy.ops.export_scene.fbx(
                filepath=path,
                use_selection=True,
                object_types={"MESH"},
                apply_unit_scale=True,
                apply_scale_options="FBX_SCALE_NONE",
                axis_forward="-Z",
                axis_up="Y",
                use_mesh_modifiers=True,
                mesh_smooth_type="FACE",
                add_leaf_bones=False,
                bake_anim=False,
            )
            print(f"  exported {path}")
        finally:
            obj.location = location

    bpy.ops.object.select_all(action="DESELECT")
    for o in previous_selection:
        o.select_set(True)
    bpy.context.view_layer.objects.active = previous_active

    if bpy.data.is_saved and not bpy.app.background:
        print("Remember to save the .blend so the SM_ names are kept.")
    elif bpy.app.background and bpy.data.filepath:
        bpy.ops.wm.save_mainfile()
        print(f"Saved renamed objects to {bpy.data.filepath}")

    print(f"Done: {len(objs)} module(s) -> {out}")


main()
