import sand3d as s3d


def sliding_roller_guide():
    fixed_bracket = fixed_bracket_body()
    sliding_plate = carriage(fixed_bracket, "sliding_plate", x=4.19, y=-0.02, z=54.98, ry=-90)
    upper_left_bushing = rod_guide(fixed_bracket, "upper_left_bushing", x=-5.81, y=-25.02, z=74.5, rx=90)
    upper_right_bushing = rod_guide(fixed_bracket, "upper_right_bushing", x=-5.81, y=24.98, z=36.47, rx=-90)
    lower_left_bushing = rod_guide(fixed_bracket, "lower_left_bushing", x=-5.81, y=-25.02, z=36.47, rx=90)
    lower_right_bushing = rod_guide(fixed_bracket, "lower_right_bushing", x=-5.81, y=24.98, z=74.5, rx=-90)
    return s3d.assembly(
        "sliding_roller_guide",
        fixed_bracket,
        sliding_plate,
        upper_left_bushing,
        upper_right_bushing,
        lower_left_bushing,
        lower_right_bushing,
    )


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(sliding_plate_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(0, 14.5))
    return carriage


def rod_guide(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    guide = s3d.at(bushing_body(name), on=frame)
    s3d.joint(f"{name}_slide", guide, frame, kind="prismatic", range=(-35, 0))
    return guide


def fixed_bracket_body():
    piece = s3d.transform(dual_rod_bracket("fixed_bracket_piece"), x=-3.06, y=-0.02, z=54.98)
    return s3d.group("fixed_bracket", piece)


def sliding_plate_body(name):
    piece = s3d.transform(mounting_plate(f"{name}_piece"), z=-5.78, rx=-90, rz=-90)
    return s3d.group(name, piece)


def bushing_body(name):
    piece = s3d.transform(roller_bushing(f"{name}_piece"), z=-7.5, rx=90)
    return s3d.group(name, piece)


def dual_rod_bracket(name, width=14.5, length=50, height=50):
    plate_depth = length / 5
    plate_width = width - height * 0.09
    plate_x = width * 0.1552
    rod_diameter = height * 0.18
    upper_z = height * 0.3904
    lower_z = -height * 0.3702
    plate = s3d.extrude(name, s3d.rect(plate_width, plate_depth), height, both=True)
    plate = s3d.at(plate, x=plate_x)
    upper = rod(name + "_upper_rod", rod_diameter, length, -width * 0.19, upper_z)
    lower = rod(name + "_lower_rod", rod_diameter, length, -width * 0.19, lower_z)
    return s3d.join(plate, upper, lower)


def rod(name, diameter, length, x, z):
    shaft = s3d.at(s3d.cylinder(name, diameter, length), rx=90, y=length / 2)
    return s3d.at(shaft, x=x, z=z)


def mounting_plate(name, width=50, thickness=10, height=110, rear_radius=9.655):
    plate = s3d.extrude(name, s3d.rect(width, height), thickness, both=True)
    plate = round_rear(plate, rear_radius)
    return s3d.at(plate, rx=90, y=-0.7766)


def round_rear(plate, radius):
    return s3d.fillet(plate, radius, edges="top")


def roller_bushing(name):
    ob = s3d.extrude(name, s3d.circle(20.0), 15.0, both=True)
    s3d.hole(ob, 10.0)
    return s3d.at(ob, rx=90)
