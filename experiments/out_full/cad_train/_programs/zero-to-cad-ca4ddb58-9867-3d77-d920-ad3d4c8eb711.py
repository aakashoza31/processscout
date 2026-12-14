import sand3d as s3d
COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
COVER_HEIGHT = 12.0
WALL_THICKNESS = 2.0
LIP_THICKNESS = 1.5
LIP_HEIGHT = 1.5
VENT_SLOT_WIDTH = 4.0
LOGO_WIDTH = 30.0
LOGO_HEIGHT = 15.0
LOGO_DEPTH = 1.0
FILLET_RADIUS = 0.3

cover = s3d.box("Cover", COVER_LENGTH, COVER_WIDTH, COVER_HEIGHT)
cavity = s3d.at(s3d.box("Cavity", COVER_LENGTH - 2 * WALL_THICKNESS, COVER_WIDTH - 2 * WALL_THICKNESS, COVER_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cover, cavity)
vent = s3d.box("Vent cutter", COVER_LENGTH - 2 * WALL_THICKNESS, VENT_SLOT_WIDTH, COVER_HEIGHT)
s3d.cut(cover, vent)
lip = s3d.at(s3d.box("Lip", COVER_LENGTH + 2 * LIP_THICKNESS, COVER_WIDTH + 2 * LIP_THICKNESS, LIP_HEIGHT), z=COVER_HEIGHT)
s3d.join(cover, lip)
logo_corner_radius = LOGO_HEIGHT * 0.1
logo_profile = s3d.rect(LOGO_WIDTH, LOGO_HEIGHT, r=logo_corner_radius)
logo = s3d.at(s3d.extrude("Logo", logo_profile, LOGO_DEPTH), z=COVER_HEIGHT + LIP_HEIGHT)
s3d.join(cover, logo)