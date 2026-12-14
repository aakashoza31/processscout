import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
BASE_THICKNESS = 6.0
CHAMFER_DISTANCE = 2.0
OVAL_WIDTH = 40.0
OVAL_HEIGHT = 30.0
BOSS_HEIGHT = 4.0
SLOT_LENGTH = 12.0
SLOT_WIDTH = 4.0
SLOT_COUNT = 8
SLOT_OFFSET = 3.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 15.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 3.0
RIB_SPACING = 20.0
RIB_COUNT = 3

base = s3d.extrude("base", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=CHAMFER_DISTANCE), BASE_THICKNESS)
boss = s3d.extrude("oval boss", s3d.ellipse(OVAL_WIDTH, OVAL_HEIGHT), BOSS_HEIGHT)
s3d.join(base, boss)
slot_tool = s3d.at(s3d.extrude("slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BASE_THICKNESS+BOSS_HEIGHT+0.2), x=PLATE_WIDTH/2-SLOT_LENGTH/2-SLOT_OFFSET, z=-0.1)
s3d.cut(base, s3d.at(slot_tool, on=s3d.ring(SLOT_COUNT, 0)))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_WIDTH-2*MOUNT_HOLE_OFFSET, PLATE_HEIGHT-2*MOUNT_HOLE_OFFSET))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, BASE_THICKNESS/2), z=0)
ribs = s3d.at(rib, on=s3d.grid(1, RIB_COUNT, 0, RIB_SPACING), y=RIB_SPACING/2)
s3d.join(base, ribs)
s3d.transform(base, y=-0.75)
