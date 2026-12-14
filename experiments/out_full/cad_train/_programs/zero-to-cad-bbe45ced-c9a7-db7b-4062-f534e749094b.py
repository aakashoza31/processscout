import sand3d as s3d

BODY_OUTER_DIAMETER = 60.0
BODY_LENGTH = 40.0
FLANGE_OUTER_DIAMETER = 80.0
FLANGE_THICKNESS = 12.0
WALL_THICKNESS = 3.0
CENTRAL_HOLE_DIAMETER = 8.5
CHAMFER_SIZE = 0.8
SLOT_WIDTH = 5.0
SLOT_LENGTH = 20.0
NUM_SLOT = 4
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 5.0
NIPPLE_RADIUS = 6.0
NIPPLE_HEIGHT = 4.0
NIPPLE_HOLE_DIAMETER = 4.5

body = s3d.extrude("Body", s3d.circle(BODY_OUTER_DIAMETER), BODY_LENGTH)
flange = s3d.at(s3d.extrude("Flange", s3d.circle(FLANGE_OUTER_DIAMETER), FLANGE_THICKNESS), z=BODY_LENGTH)
body = s3d.join(body, flange)
s3d.chamfer(body, CHAMFER_SIZE, edges="top", angle=30)
cavity_body = s3d.at(s3d.extrude("Inner body cavity", s3d.circle(BODY_OUTER_DIAMETER - 2 * WALL_THICKNESS), BODY_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
cavity_flange = s3d.at(s3d.extrude("Inner flange cavity", s3d.circle(FLANGE_OUTER_DIAMETER - 2 * WALL_THICKNESS), FLANGE_THICKNESS), z=BODY_LENGTH - WALL_THICKNESS)
cavity = s3d.join(cavity_body, cavity_flange)
s3d.cut(body, cavity)
s3d.hole(body, CENTRAL_HOLE_DIAMETER, on=s3d.Frame((0, 0, BODY_LENGTH + FLANGE_THICKNESS)))
slot_cut_depth = FLANGE_THICKNESS + WALL_THICKNESS + 1
slots = s3d.at(s3d.extrude("Flange slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), slot_cut_depth), on=s3d.ring(NUM_SLOT, FLANGE_OUTER_DIAMETER / 2 - WALL_THICKNESS - SLOT_WIDTH / 2).move(z=BODY_LENGTH + FLANGE_THICKNESS - slot_cut_depth))
s3d.cut(body, slots)
boss = s3d.at(s3d.extrude("Boss", s3d.circle(BOSS_DIAMETER), BOSS_HEIGHT), z=BOSS_HEIGHT / 2)
s3d.join(body, boss)
nipple_center = BODY_OUTER_DIAMETER / 2 - WALL_THICKNESS - NIPPLE_RADIUS - 2
nipple = s3d.at(s3d.extrude("Nipple", s3d.circle(NIPPLE_RADIUS * 2), NIPPLE_HEIGHT), x=nipple_center)
s3d.hole(nipple, NIPPLE_HOLE_DIAMETER, on=(nipple_center, 0))
s3d.join(body, nipple)
