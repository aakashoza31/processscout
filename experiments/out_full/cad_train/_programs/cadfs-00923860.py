import sand3d as s3d
LEFT_X = 0
SHORT_X = 80
FAR_X = 150
LOWER_Y = 0
LEDGE_Y = 3
UPPER_Y = 10
THICKNESS = 25

profile = s3d.poly([(LEFT_X, LEDGE_Y), (LEFT_X, UPPER_Y), (FAR_X, LOWER_Y), (SHORT_X, LOWER_Y), (SHORT_X, LEDGE_Y)])
part = s3d.extrude("ExtrudedProfile", profile, THICKNESS)
s3d.at(part, x=-(LEFT_X + FAR_X) / 2, y=-(LOWER_Y + UPPER_Y) / 2)