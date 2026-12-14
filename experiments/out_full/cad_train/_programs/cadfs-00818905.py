import sand3d as s3d

OUTER_RADIUS = 92.65
RIM_INNER_RADIUS = 80.4418
RIM_WIDTH = OUTER_RADIUS - RIM_INNER_RADIUS
RIM_THICKNESS = 10.16
SPOKE_WIDTH = 6.35
SPOKE_INNER_RADIUS = 8.0
HUB_OUTER_RADIUS = 12.7
HUB_BORE_RADIUS = 3.5
HUB_HEIGHT = RIM_THICKNESS
SEGMENTS = 192
LIP_INNER_RADIUS = 87.57
LIP_HEIGHT = 1.27
SPOKE_LENGTH = RIM_INNER_RADIUS - SPOKE_INNER_RADIUS + 4
SPOKE_CENTER = (RIM_INNER_RADIUS + SPOKE_INNER_RADIUS) / 2
SPOKE_HEIGHT = 6.35
SLOT_LENGTH = 13.0
SLOT_WIDTH = 4.0
SLOT_RADIUS = 85.5

rim = s3d.extrude("Wheel", s3d.circle(2 * OUTER_RADIUS), RIM_THICKNESS, both=True)
s3d.hole(rim, 2 * RIM_INNER_RADIUS)
rim = s3d.at(rim, z=RIM_THICKNESS / 2)
lip = s3d.extrude("Rim lip", s3d.circle(2 * OUTER_RADIUS), LIP_HEIGHT)
s3d.hole(lip, 2 * LIP_INNER_RADIUS)
lip = s3d.at(lip, z=RIM_THICKNESS)
s3d.join(rim, lip)
spoke = s3d.extrude("Spoke", s3d.rect(SPOKE_LENGTH, SPOKE_WIDTH), SPOKE_HEIGHT, both=True)
spokes = s3d.at(spoke, x=SPOKE_CENTER, z=RIM_THICKNESS / 2, on=s3d.ring(4, 0))
s3d.join(rim, spokes)
hub = s3d.extrude("Hub", s3d.circle(2 * HUB_OUTER_RADIUS), HUB_HEIGHT, both=True)
hub = s3d.at(hub, z=RIM_THICKNESS / 2)
s3d.join(rim, hub)
s3d.hole(rim, 2 * HUB_BORE_RADIUS)
slot = s3d.extrude("Rim slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), RIM_THICKNESS + 2, both=True)
slots = s3d.at(slot, z=RIM_THICKNESS / 2, rz=90, on=s3d.ring(4, SLOT_RADIUS, start=45))
s3d.cut(rim, slots)