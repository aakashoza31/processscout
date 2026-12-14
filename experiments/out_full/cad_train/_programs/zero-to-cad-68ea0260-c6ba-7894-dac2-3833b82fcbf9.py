import sand3d as s3d
import math

OUTER_RADIUS = 40.0
COVER_HEIGHT = 30.0
WALL_THICKNESS = 3.0
FLANGE_EXTRA = 8.0
FLANGE_THICKNESS = 4.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 1.5
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 30.0
BOSS_DIA = 12.0
BOSS_HEIGHT = 5.0

body = s3d.extrude("cover", s3d.circle(2 * OUTER_RADIUS), COVER_HEIGHT)
flange = s3d.at(s3d.cylinder("flange", 2 * (OUTER_RADIUS + FLANGE_EXTRA), FLANGE_THICKNESS), z=-FLANGE_THICKNESS)
s3d.join(body, flange)
s3d.pocket(body, s3d.circle(2 * (OUTER_RADIUS - WALL_THICKNESS)), depth=COVER_HEIGHT - WALL_THICKNESS, on=body.face("top"))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT), z=-FLANGE_THICKNESS-BOSS_HEIGHT)
s3d.join(body, boss)
s3d.hole(body, MOUNT_HOLE_DIA, depth=FLANGE_THICKNESS, on=[(-MOUNT_HOLE_SPACING/2, 0, -FLANGE_THICKNESS), (MOUNT_HOLE_SPACING/2, 0, -FLANGE_THICKNESS)])
groove_tool = s3d.box("groove cutter", GROOVE_DEPTH, GROOVE_WIDTH, 2 * WALL_THICKNESS)
grooves = s3d.at(groove_tool, on=s3d.ring(6, OUTER_RADIUS - WALL_THICKNESS - GROOVE_DEPTH/2).move(z=COVER_HEIGHT-FLANGE_THICKNESS-3.0))
s3d.cut(body, grooves)
s3d.soften(body, min(FILLET_RADIUS, CHAMFER_DISTANCE), angle=30)