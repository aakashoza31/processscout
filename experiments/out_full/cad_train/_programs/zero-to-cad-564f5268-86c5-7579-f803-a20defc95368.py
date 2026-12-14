import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 10.0
CHAMFER_SIZE = 0.8
CURVE_RADIUS = 12.0
PROTRUSION_HEIGHT = 5.0
HELIX_RADIUS = 12.0
HELIX_PITCH = 4.0
CHANNEL_DIAMETER = 4.0
HELIX_HEIGHT = BASE_THICKNESS - 2.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS, taper=CHAMFER_SIZE / BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("Protrusion", CURVE_RADIUS * 2, PROTRUSION_HEIGHT), z=BASE_THICKNESS)
s3d.chamfer(boss, CHAMFER_SIZE, edges="top", angle=45)
s3d.join(base, boss)
path = s3d.helix(HELIX_RADIUS * 2, HELIX_PITCH, HELIX_HEIGHT)
tool = s3d.sweep("Helical channel tool", s3d.circle(CHANNEL_DIAMETER), path)
s3d.cut(base, tool)