import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
COVER_HEIGHT = 40.0
SECTION_HEIGHT = 5.0
SCALE_FACTOR = 0.85
RIB_WIDTH = 3.0
RIB_DEPTH = 2.0
RIB_HEIGHT = 4.0
RIB_SPACING = 10.0
DRAIN_HOLE_DIA = 6.0

cover = s3d.loft("Cover",
    s3d.at(s3d.rect(BASE_LENGTH, BASE_WIDTH), z=0),
    s3d.at(s3d.rect(BASE_LENGTH * SCALE_FACTOR, BASE_WIDTH * SCALE_FACTOR), z=SECTION_HEIGHT),
    s3d.at(s3d.rect(BASE_LENGTH * SCALE_FACTOR**2, BASE_WIDTH * SCALE_FACTOR**2), z=SECTION_HEIGHT * 2),
    s3d.at(s3d.rect(BASE_LENGTH * SCALE_FACTOR**3, BASE_WIDTH * SCALE_FACTOR**3), z=SECTION_HEIGHT * 3),
    s3d.at(s3d.rect(BASE_LENGTH * SCALE_FACTOR**4, BASE_WIDTH * SCALE_FACTOR**4), z=SECTION_HEIGHT * 4),
    s3d.at(s3d.rect(BASE_LENGTH * SCALE_FACTOR**5, BASE_WIDTH * SCALE_FACTOR**5), z=SECTION_HEIGHT * 5),
    s3d.at(s3d.rect(BASE_LENGTH * SCALE_FACTOR**6, BASE_WIDTH * SCALE_FACTOR**6), z=SECTION_HEIGHT * 6),
    s3d.at(s3d.rect(BASE_LENGTH * SCALE_FACTOR**7, BASE_WIDTH * SCALE_FACTOR**7), z=SECTION_HEIGHT * 7),
    s3d.at(s3d.rect(BASE_LENGTH * SCALE_FACTOR**8, BASE_WIDTH * SCALE_FACTOR**8), z=COVER_HEIGHT))
s3d.hole(cover, DRAIN_HOLE_DIA)

rib_overlap = SECTION_HEIGHT / 1000
rib_x = BASE_LENGTH * SCALE_FACTOR**8 / 2
rib_y = BASE_WIDTH * SCALE_FACTOR**8 / 2
rib = s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT + rib_overlap)
rib_z = COVER_HEIGHT - rib_overlap
s3d.join(cover,
    s3d.at(rib, x=-RIB_SPACING / 2 + rib_x, y=-rib_y, z=rib_z),
    s3d.at(s3d.copy(rib), x=RIB_SPACING / 2 - rib_x, y=-rib_y, z=rib_z),
    s3d.at(s3d.copy(rib), x=rib_x, y=-RIB_SPACING / 2 + rib_y, z=rib_z),
    s3d.at(s3d.copy(rib), x=rib_x, y=RIB_SPACING / 2 - rib_y, z=rib_z),
    s3d.at(s3d.copy(rib), x=RIB_SPACING / 2 - rib_x, y=rib_y, z=rib_z),
    s3d.at(s3d.copy(rib), x=-RIB_SPACING / 2 + rib_x, y=rib_y, z=rib_z),
    s3d.at(s3d.copy(rib), x=-rib_x, y=RIB_SPACING / 2 - rib_y, z=rib_z),
    s3d.at(s3d.copy(rib), x=-rib_x, y=-RIB_SPACING / 2 + rib_y, z=rib_z))