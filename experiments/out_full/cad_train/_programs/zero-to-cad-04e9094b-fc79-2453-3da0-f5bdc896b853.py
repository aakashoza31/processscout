import sand3d as s3d
import math

COVER_DIAMETER = 80.0
COVER_THICKNESS = 8.0
FLANGE_WIDTH = 12.0
FLANGE_BEVEL_ANGLE = 5.0
VENT_HEX_RADIUS = 5.0
VENT_SPACING = 15.0
VENT_ROWS = 5
VENT_COLS = 6
HOLE_DIAMETER = 4.0
HOLE_COUNT = 4
BOSS_RATIO = 0.2

cover_radius = COVER_DIAMETER / 2
boss_radius = cover_radius * BOSS_RATIO
boss_height = COVER_THICKNESS * 0.6
hole_offset = cover_radius + FLANGE_WIDTH / 2
outer_radius = cover_radius + FLANGE_WIDTH
outer_top_radius = outer_radius - COVER_THICKNESS * math.tan(math.radians(FLANGE_BEVEL_ANGLE))

cover = s3d.cylinder("cover", COVER_DIAMETER, COVER_THICKNESS)
flange = s3d.revolve("flange", [(cover_radius, 0), (outer_radius, 0), (outer_top_radius, COVER_THICKNESS), (cover_radius, COVER_THICKNESS)])
s3d.join(cover, flange)

vent_tool = s3d.extrude("hex vent cutter", s3d.polygon(6, VENT_HEX_RADIUS * 2), COVER_THICKNESS)
vent_frames = [
s3d.Frame((-7.5, -30, -4)), s3d.Frame((7.5, -30, -4)),
s3d.Frame((-22.5, -15, -4)), s3d.Frame((-7.5, -15, -4)), s3d.Frame((7.5, -15, -4)), s3d.Frame((22.5, -15, -4)),
s3d.Frame((-22.5, 0, -4)), s3d.Frame((-7.5, 0, -4)), s3d.Frame((7.5, 0, -4)), s3d.Frame((22.5, 0, -4)),
s3d.Frame((-22.5, 15, -4)), s3d.Frame((-7.5, 15, -4)), s3d.Frame((7.5, 15, -4)), s3d.Frame((22.5, 15, -4)),
s3d.Frame((-7.5, 30, -4)), s3d.Frame((7.5, 30, -4)),
s3d.Frame((-22.5, -15, -4)), s3d.Frame((-7.5, -15, -4)), s3d.Frame((7.5, -15, -4)), s3d.Frame((22.5, -15, -4)),
s3d.Frame((-22.5, 0, -4)), s3d.Frame((-7.5, 0, -4)), s3d.Frame((7.5, 0, -4)), s3d.Frame((22.5, 0, -4)),
s3d.Frame((-22.5, 15, -4)), s3d.Frame((-7.5, 15, -4)), s3d.Frame((7.5, 15, -4)), s3d.Frame((22.5, 15, -4)),
s3d.Frame((-7.5, 30, -4)), s3d.Frame((7.5, 30, -4))]
vent_tool = s3d.at(vent_tool, on=vent_frames, rz=30)
s3d.cut(cover, vent_tool)

boss = s3d.cylinder("central boss", boss_radius * 2, boss_height)
s3d.join(cover, boss)
s3d.hole(cover, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, hole_offset, start=0, angle=360))