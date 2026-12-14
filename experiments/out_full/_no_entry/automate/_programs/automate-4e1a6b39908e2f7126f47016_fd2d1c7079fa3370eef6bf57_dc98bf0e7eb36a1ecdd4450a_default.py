import sand3d as s3d


def shaft_and_bearing_block():
    shaft_rotor = shaft_rotor_body()
    bearing_housing = bearing_support(shaft_rotor, "bearing_housing", x=0.01, y=2.47, z=52.42)
    return s3d.assembly("shaft_and_bearing_block", shaft_rotor, bearing_housing)


def bearing_support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bearing_housing = s3d.at(bearing_housing_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", bearing_housing, frame, kind="continuous")
    return bearing_housing


def shaft_rotor_body():
    shaft_piece = s3d.transform(shaft("shaft_rotor_piece"), x=0.01, y=2.47, z=26.19, rx=0, ry=0, rz=0)
    return s3d.group("shaft_rotor", shaft_piece)


def bearing_housing_body(name):
    bearing_housing_piece = s3d.transform(bearing_block(f"{name}_piece"), x=0, y=-2.52, z=-12.7, rx=0, ry=0, rz=0)
    return s3d.group(name, bearing_housing_piece)


def shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(9.14), 52.47, both=True))


def bearing_block(name, w=48.54, d=40.66, h=25.4, bore_d=19.05, bore_y=2.52):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(block, bore_d, on=(0, bore_y))
    return block
