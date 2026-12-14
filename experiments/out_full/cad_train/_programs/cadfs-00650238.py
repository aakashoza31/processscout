import sand3d as s3d

HALF_LENGTH = 47.5
END_RADIUS = 9.75
END_CENTER = HALF_LENGTH - END_RADIUS
BASE_THICKNESS = 4.0
SHOULDER_RADIUS = 7.75
SHOULDER_HEIGHT = 1.0
RIM_RADIUS = 6.25
RIM_HEIGHT = 1.0
CHANNEL_RADIUS = 4.75
CHANNEL_FLOOR_Z = 2.0
PIN_RADIUS = 0.75
SMALL_PIN_RADIUS = 0.7
PIN_PITCH = 2.5
PIN_ROW_OFFSET = 2.5
PIN_COUNT = 12
HOLE_DEPTH = 5.0
MOUNTING_HOLE_RADIUS = 2.75
MOUNTING_HOLE_OFFSET = 43.0


def capsule(name, radius, height, z):
    profile = s3d.poly([
        s3d.arc(center=(END_CENTER, 0), r=radius, start=-90, end=90),
        s3d.arc(center=(-END_CENTER, 0), r=radius, start=90, end=270),
    ])
    return s3d.at(s3d.extrude(name, profile, height), z=z)

body = capsule("Connector body", END_RADIUS, BASE_THICKNESS, 0)
shoulder = capsule("Shoulder", SHOULDER_RADIUS, SHOULDER_HEIGHT, BASE_THICKNESS)
rim = capsule("Inner rim", RIM_RADIUS, RIM_HEIGHT, BASE_THICKNESS + SHOULDER_HEIGHT)
s3d.join(body, shoulder, rim)
channel = capsule("Channel cutter", CHANNEL_RADIUS, BASE_THICKNESS + SHOULDER_HEIGHT + RIM_HEIGHT + 1 - CHANNEL_FLOOR_Z, CHANNEL_FLOOR_Z)
s3d.cut(body, channel)

positive_contacts = s3d.grid(PIN_COUNT, 3, PIN_PITCH, PIN_ROW_OFFSET).move(x=(PIN_COUNT + 1) * PIN_PITCH / 2)
negative_contacts = s3d.grid(PIN_COUNT, 3, PIN_PITCH, PIN_ROW_OFFSET).move(x=-(PIN_COUNT + 1) * PIN_PITCH / 2)
s3d.hole(body, 2 * PIN_RADIUS, depth=HOLE_DEPTH, on=positive_contacts + negative_contacts)
s3d.hole(body, 2 * SMALL_PIN_RADIUS, depth=HOLE_DEPTH, on=(0.0208, -2.49))
s3d.hole(body, 2 * MOUNTING_HOLE_RADIUS, depth=BASE_THICKNESS + 1, on=[(-MOUNTING_HOLE_OFFSET, 0), (MOUNTING_HOLE_OFFSET, 0)])