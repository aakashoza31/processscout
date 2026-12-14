import sand3d as s3d

SHAFT_DIAMETER = 30
COLLAR_OUTER_DIAMETER = 80
COLLAR_LENGTH = 20
BOSS_DIAMETER = 50
BOSS_HEIGHT = 12
FILLET_RADIUS = 3
SET_SCREW_HOLE_DIAMETER = 5
RELIEF_SLOT_WIDTH = 8
RELIEF_SLOT_DEPTH = 5
NUM_SLOTS = 4
HOLE_DEPTH = BOSS_HEIGHT / 2

shaft_radius = SHAFT_DIAMETER / 2
collar_radius = COLLAR_OUTER_DIAMETER / 2
boss_radius = BOSS_DIAMETER / 2
top_z = COLLAR_LENGTH + BOSS_HEIGHT
inner_fillet_start = shaft_radius + FILLET_RADIUS
profile = [(shaft_radius, 0), (collar_radius, 0), (collar_radius, COLLAR_LENGTH), (boss_radius, COLLAR_LENGTH), (boss_radius, top_z - FILLET_RADIUS), s3d.arc(center=(boss_radius - FILLET_RADIUS, top_z - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90), (inner_fillet_start, top_z), s3d.arc(center=(inner_fillet_start, top_z - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180)]
collar = s3d.revolve("collar", profile)
slot = s3d.at(s3d.box("relief_slot", RELIEF_SLOT_WIDTH, RELIEF_SLOT_DEPTH * 2, BOSS_HEIGHT), z=COLLAR_LENGTH)
s3d.cut(collar, s3d.at(slot, on=s3d.ring(NUM_SLOTS, boss_radius - RELIEF_SLOT_WIDTH / 2)))