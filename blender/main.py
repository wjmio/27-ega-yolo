from pathlib import Path
import math
import json
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

scene = bpy.context.scene
camera = scene.camera
plate = bpy.data.objects["Plate"]
dot = bpy.data.objects["dot1"]
dots = [dot]

scene.render.image_settings.file_format = "PNG"
output_dir = Path(__file__).resolve().parent / "output"
dataset_dir = output_dir / "dataset"
image_dir = dataset_dir / "images"
annotation_dir = dataset_dir / "annotations"
output_dir.mkdir(exist_ok=True)
dataset_dir.mkdir(exist_ok=True)
image_dir.mkdir(exist_ok=True)
annotation_dir.mkdir(exist_ok=True)

def project(scene, camera, point):
    p = world_to_camera_view(scene, camera, point)

    render = scene.render
    scale = render.resolution_percentage / 100

    width = render.resolution_x * scale
    height = render.resolution_y * scale

    u = p.x * width
    v = (1 - p.y) * height

    return u, v, p.z

def get_keypoint(scene, camera, dot):
    local_point = Vector((0, 0, 0.001))
    world_point = dot.matrix_world @ local_point
    u, v, depth = project(scene, camera, world_point)

    return {
        "name": dot.name,
        "x": u,
        "y": v,
        "depth": depth,
    }

def get_annotation(scene, plate, dots, image_name):
    render = scene.render
    scale = render.resolution_percentage / 100

    keypoints = [
        get_keypoint(scene, scene.camera, dot)
        for dot in dots
    ]

    return {
        "image":str(image_name),
        "width": int(render.resolution_x * scale),
        "height": int(render.resolution_y * scale),
        "objects": [
            {
                "name": plate.name,
                "yaw_deg": math.degrees(plate.rotation_euler.z),
                "keypoints": keypoints,
            }
        ],
    }

def rotate_plate(angle):
    plate.rotation_euler.z = math.radians(angle)

def update_scene():
    bpy.context.view_layer.update()

def save_annotation(annotation, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(annotation, f, indent=2)

def render_image(image_path):
    """
    return saved image name
    """
    scene.render.filepath = str(image_path)
    bpy.ops.render.render(write_still=True)

for index, angle in enumerate(range(-60, 61, 5)):
    name = f"{index:05d}"
    image_path = image_dir / f"{name}.png"
    annotation_path = annotation_dir / f"{name}.json"
    rotate_plate(angle)
    update_scene()
    render_image(image_path)
    annotation = get_annotation(scene, plate, dots, image_path)
    save_annotation(annotation, annotation_path)
