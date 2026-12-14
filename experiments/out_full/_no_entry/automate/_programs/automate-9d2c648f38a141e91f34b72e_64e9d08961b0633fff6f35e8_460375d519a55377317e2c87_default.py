import sand3d as s3d


def rotating_paddle():
    shaft_support = shaft_support_body()
    paddle_rotor = paddle(shaft_support, "paddle_rotor", x=-23.97, y=67.51, z=11.01, rx=90)
    return s3d.assembly("rotating_paddle", shaft_support, paddle_rotor)


def paddle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    paddle_rotor = s3d.at(paddle_rotor_body(name), on=frame)
    s3d.joint(f"{name}_spin", paddle_rotor, frame, kind="continuous")
    return paddle_rotor


def shaft_support_body():
    shaft_collar_1 = s3d.transform(rod("shaft_collar_1_piece", d=22, length=5), x=-23.97, y=-34.99, z=11.01)
    paddle_shaft = s3d.transform(rod("paddle_shaft_piece", d=17, length=100), x=-23.97, y=17.51, z=11.01)
    shaft_collar_2 = s3d.transform(rod("shaft_collar_2_piece", d=22, length=5), x=-23.97, y=-64.99, z=11.01)
    shaft_spacer = s3d.transform(shaft_spacer_part("shaft_spacer_piece"), x=-23.97, y=-49.99, z=11.01)
    return s3d.group("shaft_support", shaft_collar_1, paddle_shaft, shaft_collar_2, shaft_spacer)


def paddle_rotor_body(name):
    paddle_rotor_piece = s3d.transform(paddle_blade(f"{name}_piece"), x=24.43, y=0, z=50, rx=-90)
    return s3d.group(name, paddle_rotor_piece)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)


def paddle_blade(name):
    plate = s3d.extrude("plate", s3d.rect(50, 100), 10, both=True)
    plate = s3d.transform(plate, x=9.43, z=-0.39)
    sleeve = s3d.extrude("sleeve", s3d.circle(20), 100, both=True)
    sleeve = s3d.transform(sleeve, x=-24.43, z=-0.39, rx=90)
    bore = s3d.extrude("bore", s3d.circle(18), 100, both=True)
    bore = s3d.transform(bore, x=-24.43, z=-0.39, rx=90)
    s3d.cut(sleeve, bore)
    s3d.join(plate, sleeve)
    return plate


def shaft_spacer_part(name):
    return s3d.extrude(name, s3d.rect(19.0, 25.0), 10.0, both=True)
