import sand3d as s3d
import math

DISC_DIAMETER = 80
DISC_THICKNESS = 10
BOSS_RADIUS = 12
BOSS_HEIGHT = 15
CENTRAL_HOLE_DIA = 6
PERIPHERAL_HOLE_DIA = 8
HOLE_OFFSET = 25
CLAMP_SLOT_LENGTH = 60
CLAMP_SLOT_WIDTH = 12
RIB_WIDTH = 4
RIB_HEIGHT = 5
RIB_OFFSET = 30
CHAMFER_SIZE = 1
FILLET_RADIUS = 2

base = s3d.extrude("Disc", s3d.circle(DISC_DIAMETER), DISC_THICKNESS)
s3d.pocket(base, s3d.rect(CLAMP_SLOT_LENGTH, CLAMP_SLOT_WIDTH), depth=DISC_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=DISC_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, CENTRAL_HOLE_DIA, on=(0, 0))
s3d.hole(base, PERIPHERAL_HOLE_DIA, on=s3d.ring(4, HOLE_OFFSET, start=0, angle=360).turn(rz=45))
s3d.chamfer(base, min(CHAMFER_SIZE, FILLET_RADIUS), edges="top", angle=30)
ribs = s3d.at(s3d.box("Underside rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(2, 2, 2 * RIB_OFFSET, 2 * RIB_OFFSET), z=-RIB_HEIGHT)
s3d.join(base, ribs)