import sand3d as s3d
import math

NUM_TEETH = 60
MODULE = 1.0
PITCH_DIAMETER = MODULE * NUM_TEETH
PITCH_RADIUS = PITCH_DIAMETER / 2.0
ROOT_RADIUS = PITCH_RADIUS - 2.0
ADDENDUM = 2.0
HUB_RADIUS = 12.0
HUB_HEIGHT = 8.0
GEAR_THICKNESS = 6.0
KNURL_RADIUS = 1.0
KNURL_HEIGHT = 2.0
KNURL_PITCH = 6.0
TOOTH_HEIGHT = ADDENDUM
TOOTH_WIDTH = (2 * math.pi * ROOT_RADIUS) / NUM_TEETH * 0.6
TOOTH_THICKNESS = GEAR_THICKNESS
TAPER_ANGLE = 2.0
OVERLAP = 0.5
INTERSECT = 0.2
KNURL_COUNT = int(2 * math.pi * HUB_RADIUS / KNURL_PITCH)

solid = s3d.at(s3d.cylinder("Gear hub", 2 * HUB_RADIUS, HUB_HEIGHT), z=-HUB_HEIGHT / 2)
body = s3d.at(s3d.cylinder("Gear body", 2 * ROOT_RADIUS, GEAR_THICKNESS), z=HUB_HEIGHT - INTERSECT - GEAR_THICKNESS / 2)
s3d.join(solid, body)
knurls = s3d.at(s3d.cylinder("Knurls", 2 * KNURL_RADIUS, KNURL_HEIGHT), on=s3d.ring(KNURL_COUNT, HUB_RADIUS - KNURL_RADIUS / 2), z=HUB_HEIGHT / 2 - KNURL_HEIGHT / 2)
s3d.join(solid, knurls)
tooth_center_radius = ROOT_RADIUS - OVERLAP / 2
tooth_center_z = HUB_HEIGHT + TOOTH_THICKNESS / 2
tooth_radial_width = TOOTH_WIDTH + OVERLAP
taper_inset = TOOTH_THICKNESS * math.tan(math.radians(TAPER_ANGLE))
tooth = s3d.extrude("Gear tooth", s3d.rect(tooth_radial_width, TOOTH_HEIGHT), TOOTH_THICKNESS, taper=TAPER_ANGLE)
tooth = s3d.at(tooth, z=tooth_center_z - TOOTH_THICKNESS / 2)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, tooth_center_radius))
s3d.join(solid, teeth)
s3d.transform(solid, z=HUB_HEIGHT / 2)