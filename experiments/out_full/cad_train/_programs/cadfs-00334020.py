import sand3d as s3d

MAIN_RADIUS = 12.7
MAIN_DEPTH = 25
PIN_RADIUS = 5
PIN_DEPTH = 25
PIN_CENTER_Z = 20

main = s3d.cylinder("Solid", 2 * MAIN_RADIUS, MAIN_DEPTH)
pin = s3d.at(s3d.cylinder("pin", 2 * PIN_RADIUS, PIN_DEPTH), y=0, z=PIN_CENTER_Z, rx=90)
s3d.join(main, pin)