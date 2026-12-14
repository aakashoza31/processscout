import sand3d as s3d


def folding_trestle():
    fixed_legs = fixed_legs_body()
    left_legs = legs(fixed_legs, "left_legs", x=-111.91, y=52.11, z=1183.06, rx=90, ry=10)
    right_legs = legs(fixed_legs, "right_legs", x=111.94, y=-52.01, z=1159.44, rx=90, ry=10, rz=180, range=(-392.2, 0))
    return s3d.assembly("folding_trestle", fixed_legs, left_legs, right_legs)


def legs(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-386.8, 0)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    legs_piece = s3d.at(legs_body(name), on=frame)
    s3d.joint(f"{name}_slide", legs_piece, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", legs_piece, frame, kind="continuous")
    return legs_piece


def fixed_legs_body():
    trestle_leg_1 = trestle_leg("trestle_leg_1")
    trestle_leg_1 = s3d.transform(trestle_leg_1, x=-208.95, y=77.51, z=632.75, ry=10)
    trestle_leg_3 = trestle_leg("trestle_leg_3")
    trestle_leg_3 = s3d.transform(trestle_leg_3, x=208.97, y=-82.81, z=609.13, ry=10, rz=180)
    return s3d.group("fixed_legs", trestle_leg_1, trestle_leg_3)


def legs_body(name):
    piece = trestle_leg(f"{name}_piece")
    piece = s3d.transform(piece, y=-558.8, z=361.41, rx=-90)
    return s3d.group(name, piece)


def trestle_leg(name, w=101.6, d=50.8, h=1219.2, bore_d=25.4, bore_z=558.8):
    slope = w * 0.17 / 2
    profile = s3d.poly([(-w / 2, -h / 2), (w / 2, -h / 2 + slope), (w / 2, h / 2), (-w / 2, h / 2)])
    leg = s3d.extrude(name, profile, d, both=True)
    leg = s3d.at(leg, rx=90)
    s3d.hole(leg, bore_d, on=s3d.Frame((0, 0, bore_z), normal=(0, 1, 0)))
    return leg
