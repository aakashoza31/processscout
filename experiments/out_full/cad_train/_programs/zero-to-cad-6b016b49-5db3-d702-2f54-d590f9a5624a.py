import sand3d as s3d
OUTER_DIA = 80.0
INNER_DIA = 40.0
RING_THICKNESS = 10.0
BOSS_RADIAL_THICKNESS = 5.0
BOSS_HEIGHT = 5.0
THREAD_DIA = 18.0
THREAD_LENGTH = 8.0
THREAD_PITCH = 2.0
THREAD_PROFILE_WIDTH = 1.5
THREAD_PROFILE_HEIGHT = 1.0
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 4.0
SLOT_LENGTH = 15.0
RELIEF_RADIUS = 6.0
RELIEF_DEPTH = 2.0
TAB_THICKNESS = 2.0
TAB_HEIGHT = 4.0
NUM_TABS = 4
outer_radius = OUTER_DIA / 2
inner_radius = INNER_DIA / 2
boss_inner_radius = outer_radius - BOSS_RADIAL_THICKNESS
top = RING_THICKNESS + BOSS_HEIGHT
cutter_height = top + CHAMFER_SIZE * 2
section = [(outer_radius - CHAMFER_SIZE, 0), (outer_radius, CHAMFER_SIZE), (outer_radius, RING_THICKNESS), (boss_inner_radius, RING_THICKNESS), (boss_inner_radius, top), (inner_radius, top), (inner_radius, CHAMFER_SIZE), (inner_radius + CHAMFER_SIZE, 0)]
ring = s3d.revolve("Ring", section)
slot = s3d.box("Slot", SLOT_WIDTH, SLOT_LENGTH, cutter_height)
slot = s3d.at(slot, x=-(outer_radius - SLOT_WIDTH / 2), z=-CHAMFER_SIZE)
tabs = s3d.at(s3d.box("Tab cut", TAB_HEIGHT, TAB_THICKNESS, cutter_height), on=s3d.ring(NUM_TABS, outer_radius), z=-CHAMFER_SIZE)
s3d.cut(ring, slot, tabs)