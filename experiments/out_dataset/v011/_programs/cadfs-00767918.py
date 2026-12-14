import sand3d as s3d
LENGTH = 76
LEG = 12
THICKNESS = 1.4
HORIZONTAL_HOLE_RADIUS = 1.5
HORIZONTAL_HOLE_POSITIONS = (6, 70)
VERTICAL_HOLE_RADIUS = 1.15
VERTICAL_HOLE_POSITIONS = (24.01, 51.99)
VERTICAL_HOLE_HEIGHT = 4.6
NOTCH_START = 26.5
NOTCH_END = 49.5
NOTCH_BOTTOM = 10.6
horizontal = s3d.at(s3d.box("horizontal leg", LENGTH, LEG, THICKNESS), x=0, y=0)
upright = s3d.at(s3d.box("upright leg", LENGTH, THICKNESS, LEG), x=0, y=-LEG / 2 + THICKNESS / 2)
part = s3d.join(horizontal, upright)
s3d.hole(part, 2 * HORIZONTAL_HOLE_RADIUS, on=[s3d.Frame((x - LENGTH / 2, 0, 0)) for x in HORIZONTAL_HOLE_POSITIONS])
s3d.hole(part, 2 * VERTICAL_HOLE_RADIUS, on=[s3d.Frame((x - LENGTH / 2, -LEG / 2 + THICKNESS / 2, VERTICAL_HOLE_HEIGHT), normal=(0, -1, 0)) for x in VERTICAL_HOLE_POSITIONS])
notch = s3d.at(s3d.box("top notch tool", NOTCH_END - NOTCH_START, THICKNESS * 3, LEG - NOTCH_BOTTOM), x=(NOTCH_START + NOTCH_END) / 2 - LENGTH / 2, y=-LEG / 2 + THICKNESS / 2, z=NOTCH_BOTTOM)
s3d.cut(part, notch)