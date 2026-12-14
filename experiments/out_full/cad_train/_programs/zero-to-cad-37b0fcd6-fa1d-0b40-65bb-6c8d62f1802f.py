import sand3d as s3d

OUTER_RADIUS = 45.0
GUSSET_RADIUS = 30.0
GUSSET_THICKNESS = 4.0
BOSS_RADIUS = 10.0
PLATE_THICKNESS = 10.0
EXTRA_GUSSET_HEIGHT = 2.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 2.0
RIB_COUNT = 3

RIB_LENGTH = OUTER_RADIUS - BOSS_RADIUS

plate = s3d.at(s3d.cylinder("Result", 2 * OUTER_RADIUS, PLATE_THICKNESS), z=PLATE_THICKNESS / 2)
ring = s3d.at(s3d.tube("gusset", 2 * GUSSET_RADIUS, 2 * (GUSSET_RADIUS - GUSSET_THICKNESS), PLATE_THICKNESS + EXTRA_GUSSET_HEIGHT), z=PLATE_THICKNESS / 2)
plate = s3d.join(plate, ring)

def rib(angle):
    bar = s3d.box("rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT)
    return s3d.at(bar, x=BOSS_RADIUS + RIB_LENGTH / 2, z=0, rz=angle)

ribs = [rib(0), rib(360 / RIB_COUNT), rib(720 / RIB_COUNT)]
plate = s3d.join(plate, ribs)