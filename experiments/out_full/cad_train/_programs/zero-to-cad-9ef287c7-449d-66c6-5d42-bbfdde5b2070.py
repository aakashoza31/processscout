import sand3d as s3d
import math

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
WALL_THICKNESS = 2.0
INNER_CAVITY_DEPTH = 6.0
BASE_HEIGHT = WALL_THICKNESS * 2 + INNER_CAVITY_DEPTH
EDGE_MARGIN = 10.0
VENT_SPACING = 12.0
VENT_RADIUS = 2.0
FILLET_RADIUS = 0.5
RIB_WIDTH = 10.0
RIB_LENGTH = 30.0
RIB_THICKNESS = 1.0
TAB_WIDTH = 8.0
TAB_HEIGHT = 12.0
TAB_THICKNESS = 2.0

cover = s3d.box("Cover", COVER_LENGTH, COVER_WIDTH, BASE_HEIGHT)
s3d.pocket(cover, s3d.rect(COVER_LENGTH - 2 * WALL_THICKNESS, COVER_WIDTH - 2 * WALL_THICKNESS), depth=BASE_HEIGHT - WALL_THICKNESS, on=cover.face("top"))
s3d.hole(cover, 2 * VENT_RADIUS, on=s3d.grid(6, 1, VENT_SPACING), depth=BASE_HEIGHT)
s3d.fillet(cover, FILLET_RADIUS, edges="top")
rib = s3d.box("Reinforcement rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS)
rib = s3d.at(rib, z=WALL_THICKNESS)
s3d.join(cover, rib)
tab = s3d.box("Mounting tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT)
tab = s3d.at(tab, x=COVER_LENGTH / 2 + TAB_WIDTH / 2, y=-COVER_WIDTH / 2 + TAB_HEIGHT / 2, z=BASE_HEIGHT / 2 - TAB_HEIGHT / 2)
s3d.join(cover, tab)