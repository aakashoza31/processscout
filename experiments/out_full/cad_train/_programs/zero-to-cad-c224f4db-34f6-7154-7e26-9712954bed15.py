import sand3d as s3d

BASE_RADIUS = 20.0
BOSS_HEIGHT = 10.0
ARM_LENGTH = 70.0
ARM_START_RADIUS = 18.0
ARM_END_RADIUS = 6.0
GRIP_LENGTH = 30.0
TAPER_END_Z = ARM_LENGTH - GRIP_LENGTH
GRIP_RADIUS = 12.0
KNURL_BUMP_RADIUS = 0.75
KNURL_BUMP_HEIGHT = 1.5
KNURL_COUNT = 20
KNURL_ROWS = 3
KNURL_ROW_SPACING = GRIP_LENGTH / (KNURL_ROWS + 1)

body = s3d.revolve("Body", [
    (0, 0),
    (BASE_RADIUS, 0),
    (BASE_RADIUS, BOSS_HEIGHT),
    (ARM_START_RADIUS, BOSS_HEIGHT),
    (ARM_END_RADIUS, TAPER_END_Z),
    (GRIP_RADIUS, TAPER_END_Z),
    (GRIP_RADIUS, ARM_LENGTH),
    (0, ARM_LENGTH),
])

knurl_offset = GRIP_RADIUS - KNURL_BUMP_RADIUS / 2
for row in range(KNURL_ROWS):
    z_pos = TAPER_END_Z + (row + 1) * KNURL_ROW_SPACING
    bumps = s3d.at(
        s3d.cylinder("KnurlBump", KNURL_BUMP_RADIUS * 2, KNURL_BUMP_HEIGHT),
        on=s3d.ring(KNURL_COUNT, knurl_offset).move(z=z_pos),
    )
    s3d.join(body, bumps)