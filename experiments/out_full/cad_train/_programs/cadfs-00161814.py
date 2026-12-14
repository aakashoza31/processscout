import sand3d as s3d
LENGTH = 50.8
BASE_HEIGHT = 3.175
VALLEY_DEPTH = 2.54
EXTRUSION_DEPTH = 25.4
TOOTH_PITCH = 1.27
TOOTH_HALF_PITCH = TOOTH_PITCH / 2
TOOTH_COUNT = 38
profile = [(0, 0), (LENGTH, 0), (LENGTH, BASE_HEIGHT)]
for tooth_index in range(TOOTH_COUNT):
    valley_x = LENGTH - TOOTH_HALF_PITCH - tooth_index * TOOTH_PITCH
    profile.extend([(valley_x, VALLEY_DEPTH), (valley_x - TOOTH_HALF_PITCH, BASE_HEIGHT)])
profile.append((0, BASE_HEIGHT))
part = s3d.extrude("serrated_extrusion", s3d.poly(profile), EXTRUSION_DEPTH)
s3d.at(part, x=-LENGTH / 2, y=-BASE_HEIGHT / 2)