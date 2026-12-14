import sand3d as s3d

COVER_DIAMETER = 80.0
COVER_THICKNESS = 5.0
OUTER_RIM_WIDTH = 5.0
RIB_HEIGHT = 3.0
RIB_PENETRATION = 0.5
RIB_THICKNESS = 2.0
DOME_RADIUS = 20.0
DOME_PENETRATION = 0.5
HOLE_DIAMETER = 4.0
HOLE_COUNT = 6
HOLE_CIRCLE_RADIUS = 12.0
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 3.0
SLOT_COUNT = 4
CHAMFER_SIZE = 0.4
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 2.0

base = s3d.cylinder("cover", COVER_DIAMETER, COVER_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=COVER_THICKNESS)
s3d.join(base, boss)
rim_outer = s3d.at(s3d.cylinder("rim outer", COVER_DIAMETER, RIB_HEIGHT + RIB_PENETRATION), z=COVER_THICKNESS - RIB_PENETRATION)
rim_inner = s3d.at(s3d.cylinder("rim inner", COVER_DIAMETER - 2 * OUTER_RIM_WIDTH, RIB_HEIGHT + RIB_PENETRATION + COVER_THICKNESS), z=COVER_THICKNESS - RIB_PENETRATION)
s3d.cut(rim_outer, rim_inner)
s3d.join(base, rim_outer)
dome = s3d.at(s3d.sphere("dome", 2 * DOME_RADIUS), z=COVER_THICKNESS + BOSS_HEIGHT - DOME_PENETRATION)
clip = s3d.box("dome clip", COVER_DIAMETER, COVER_DIAMETER, 2 * DOME_RADIUS)
s3d.intersect(dome, clip)
s3d.join(base, dome)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS))
slots = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_HEIGHT, RIB_HEIGHT), z=COVER_THICKNESS)
slot_radius = (COVER_DIAMETER - OUTER_RIM_WIDTH) / 2
slot_frames = [s3d.Frame((slot_radius, 0, 0)), s3d.Frame((0, slot_radius, 0)), s3d.Frame((-slot_radius, 0, 0)), s3d.Frame((0, -slot_radius, 0))]
s3d.cut(base, s3d.at(slots, on=slot_frames))
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
