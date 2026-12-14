import sand3d as s3d
MAJOR_RADIUS = 44.45
TUBE_RADIUS = 2.54
PIN_RADIUS = 1.905
PIN_FILLET_RADIUS = 0.889
PIN_PLANE_OFFSET = 53.34
PIN_DEPTH = 25.4
PIN_INNER = PIN_PLANE_OFFSET - PIN_DEPTH
PIN_LENGTH = PIN_PLANE_OFFSET - PIN_INNER
PIN_CENTER = (PIN_PLANE_OFFSET + PIN_INNER) / 2
ring = s3d.torus("Ring", MAJOR_RADIUS * 2, TUBE_RADIUS * 2)
pin = s3d.cylinder("Pin", PIN_RADIUS * 2, PIN_LENGTH)
pin = s3d.fillet(pin, PIN_FILLET_RADIUS, edges="all")
pin = s3d.at(pin, rx=90, y=PIN_PLANE_OFFSET)
pin_other = s3d.transform(s3d.copy(pin), mirror="y")
s3d.join(ring, pin, pin_other)