import sand3d as s3d
import math

COVER_RADIUS = 45.0
COVER_HEIGHT = 30.0
WALL_THICKNESS = 3.0
RIM_MARGIN = 2.0
VENT_WIDTH = 20.0
VENT_HEIGHT = 8.0
VENT_CENTER_Z = 12.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_SPACING = 30.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 6.0
CHAMFER_DIST = 0.8

cover = s3d.cone("cover", 2 * COVER_RADIUS, COVER_HEIGHT, d2=2 * (COVER_RADIUS + RIM_MARGIN))
cavity = s3d.at(s3d.cone("cavity", 2 * (COVER_RADIUS - WALL_THICKNESS), COVER_HEIGHT - 2 * WALL_THICKNESS, d2=2 * (COVER_RADIUS + RIM_MARGIN - WALL_THICKNESS)), z=WALL_THICKNESS)
s3d.cut(cover, cavity)
vent = s3d.at(s3d.box("vent cutter", WALL_THICKNESS + 0.2, VENT_WIDTH, VENT_HEIGHT), x=COVER_RADIUS + (WALL_THICKNESS + 0.2) / 2, y=0, z=VENT_CENTER_Z - VENT_HEIGHT / 2)
s3d.cut(cover, vent)
s3d.hole(cover, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=WALL_THICKNESS)
s3d.join(cover, boss)
s3d.chamfer(cover, CHAMFER_DIST, angle=30)