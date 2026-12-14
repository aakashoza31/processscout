import sand3d as s3d

TUBE_OUTER_RADIUS = 10.0
TUBE_LENGTH = 40.0
FLANGE_RADIUS = 25.0
FLANGE_THICKNESS = 8.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 2.0
SLOT_HEIGHT = 5.0
VENT_SLOT_COUNT = 12
VENT_OFFSET = 2.0
CHAMFER_DISTANCE = 0.5
HOLE_RADIUS = 3.0
HOLE_SPACING = 20.0
BOSS_RECESS = 1.0
RIB_COUNT = 6
RIB_WIDTH = 1.5
RIB_DEPTH = 2.0

boss_radius = TUBE_OUTER_RADIUS - WALL_THICKNESS - BOSS_RECESS
boss_height = FLANGE_THICKNESS / 2
inner_tube_radius = TUBE_OUTER_RADIUS - WALL_THICKNESS
inner_flange_radius = FLANGE_RADIUS - WALL_THICKNESS
vent_radius = FLANGE_RADIUS - SLOT_HEIGHT / 2 - VENT_OFFSET
cutter_extra = WALL_THICKNESS
total_height = TUBE_LENGTH + FLANGE_THICKNESS

part = s3d.cylinder("tube", 2 * TUBE_OUTER_RADIUS, TUBE_LENGTH)
flange = s3d.at(s3d.cylinder("flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS), z=TUBE_LENGTH)
s3d.join(part, flange)
bore = s3d.at(s3d.cylinder("bore", 2 * inner_tube_radius, TUBE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(part, bore)
cavity = s3d.at(s3d.cylinder("flange cavity", 2 * inner_flange_radius, FLANGE_THICKNESS - 2 * WALL_THICKNESS), z=TUBE_LENGTH + WALL_THICKNESS)
s3d.cut(part, cavity)
boss = s3d.at(s3d.cylinder("boss", 2 * boss_radius, boss_height), z=total_height - boss_height)
s3d.join(part, boss)
vent = s3d.at(s3d.box("vent", SLOT_HEIGHT, SLOT_WIDTH, FLANGE_THICKNESS + cutter_extra), z=TUBE_LENGTH)
s3d.cut(part, s3d.at(vent, on=s3d.ring(VENT_SLOT_COUNT, vent_radius)))
rib_radius = boss_radius - RIB_DEPTH / 2
rib = s3d.at(s3d.box("rib cut", RIB_WIDTH, RIB_DEPTH, boss_height + cutter_extra), z=total_height - (boss_height + cutter_extra) / 2)
s3d.cut(part, s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_radius)))
s3d.hole(part, 2 * HOLE_RADIUS, on=[(-HOLE_SPACING / 2, 0), (HOLE_SPACING / 2, 0)])