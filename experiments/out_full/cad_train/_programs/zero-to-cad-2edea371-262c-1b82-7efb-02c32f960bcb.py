import sand3d as s3d

GEAR_OUTER_DIA = 80.0
GEAR_INNER_DIA = 40.0
GEAR_THICKNESS = 20.0
NUM_TEETH = 30
TOOTH_HEIGHT = 5.0
HUB_DIA = 30.0
HUB_LENGTH = 12.0
KNURL_PITCH = 4.0
KNURL_DEPTH = 1.0
THREAD_DIA = 6.0
THREAD_LENGTH = 10.0

TOOTH_WIDTH = GEAR_OUTER_DIA * 3.14 / NUM_TEETH * 0.6
NUM_KNURL = int(360 / KNURL_PITCH)
gear = s3d.at(s3d.extrude("Gear", s3d.circle(GEAR_INNER_DIA), GEAR_THICKNESS, taper=-45), z=HUB_LENGTH / 2)
teeth = s3d.at(s3d.extrude("tooth", s3d.rect(TOOTH_HEIGHT, TOOTH_WIDTH), GEAR_THICKNESS), on=s3d.ring(NUM_TEETH, GEAR_OUTER_DIA / 2 - TOOTH_HEIGHT / 2), z=HUB_LENGTH / 2)
hub = s3d.cylinder("hub", HUB_DIA, HUB_LENGTH)
ridges = s3d.at(s3d.cylinder("ridge", KNURL_PITCH, KNURL_DEPTH), on=s3d.ring(NUM_KNURL, HUB_DIA / 2 + KNURL_DEPTH / 2), z=HUB_LENGTH + KNURL_DEPTH / 2)
s3d.join(gear, teeth, hub, ridges)
s3d.hole(gear, THREAD_DIA)
