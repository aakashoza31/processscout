import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 5.0
SHOULDER_WIDTH = 70.0
SHOULDER_DEPTH = 30.0
SHOULDER_HEIGHT = 8.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 6.0
RIB_SPACING = 8.0
RIB_HEIGHT = 5.0
CLIP_THICKNESS = 8.0
CLIP_HEIGHT = 30.0
CLIP_EXTENSION = 20.0
CLIP_HOLE_DIAMETER = 10.0
CHAMFER_DISTANCE = 1.0

base = s3d.box("Part", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
shoulder = s3d.at(s3d.box("Shoulder", SHOULDER_WIDTH, SHOULDER_DEPTH, SHOULDER_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, shoulder)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), z=BASE_THICKNESS + SHOULDER_HEIGHT)
ribs = s3d.at(ribs, on=s3d.grid(9, 1, RIB_SPACING).move(x=-2))
s3d.join(base, ribs)
clip_x = -BASE_WIDTH / 2 + CLIP_THICKNESS / 2
clip_y = -BASE_DEPTH / 2 - CLIP_EXTENSION / 2
clip_z = BASE_THICKNESS + CLIP_EXTENSION / 2
clip = s3d.at(s3d.box("Clip", CLIP_THICKNESS, CLIP_HEIGHT, CLIP_EXTENSION), x=clip_x, y=clip_y, z=BASE_THICKNESS)
s3d.chamfer(clip, CHAMFER_DISTANCE, edges="top")
s3d.hole(clip, CLIP_HOLE_DIAMETER, on=s3d.Frame((clip_x, -BASE_DEPTH / 2 - CLIP_EXTENSION, clip_z), normal=(0, 1, 0)), depth=CLIP_EXTENSION)
s3d.join(base, clip)