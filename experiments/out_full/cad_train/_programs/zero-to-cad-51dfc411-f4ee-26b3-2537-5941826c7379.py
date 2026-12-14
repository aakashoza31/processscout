import sand3d as s3d

BASE_WIDTH = 60.0
BASE_DEPTH = 40.0
BASE_HEIGHT = 12.0
SHOULDER_DIAMETER = 45.0
SHOULDER_HEIGHT = 8.0
SIDE_NOTCH_WIDTH = 20.0
SIDE_NOTCH_HEIGHT = 6.0
BLIND_HOLE_DIAMETER = 8.0
BLIND_HOLE_DEPTH = 10.0
CHAMFER_DISTANCE = 2.0

part = s3d.box("Part", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
s3d.chamfer(part, CHAMFER_DISTANCE, edges="side")
shoulder = s3d.at(s3d.cylinder("shoulder", SHOULDER_DIAMETER, SHOULDER_HEIGHT), z=BASE_HEIGHT)
s3d.join(part, shoulder)
pocket = s3d.extrude("side pocket", s3d.rect(SIDE_NOTCH_WIDTH, SIDE_NOTCH_HEIGHT), BLIND_HOLE_DEPTH, both=True)
pocket = s3d.at(pocket, x=0, y=-BASE_DEPTH/2 + BLIND_HOLE_DEPTH/2, z=BASE_HEIGHT/2, rx=90)
island = s3d.cylinder("island", BLIND_HOLE_DIAMETER, BLIND_HOLE_DEPTH)
island = s3d.at(island, x=0, y=-BASE_DEPTH/2 + BLIND_HOLE_DEPTH/2, z=BASE_HEIGHT/2, rx=90)
s3d.cut(pocket, island)
s3d.cut(part, pocket)