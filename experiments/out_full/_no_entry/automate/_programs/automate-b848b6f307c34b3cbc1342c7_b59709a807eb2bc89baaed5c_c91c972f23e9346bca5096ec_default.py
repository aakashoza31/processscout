import sand3d as s3d
import math


def rotating_wedge_mechanism():
    drive_rotor = drive_rotor_body()
    middle_rotor = rotor(drive_rotor, "middle_rotor", x=-2.3, y=1.49, z=4.36)
    output_rotor = rotor(middle_rotor, "output_rotor", y=6.26, z=-2.16, rx=60)
    return s3d.assembly("rotating_wedge_mechanism", drive_rotor, middle_rotor, output_rotor)


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotor_piece_body = s3d.at(rotor_body(name), on=frame)
    s3d.joint(f"{name}_spin", rotor_piece_body, frame, kind="continuous")
    return rotor_piece_body


def drive_rotor_body():
    wedge_1 = s3d.transform(wedge("wedge_1"), x=-2.3, y=2.74, z=10.86, rx=-120)
    wedge_3 = s3d.transform(wedge("wedge_3"), x=2.27, y=-6.49, z=9.5)
    return s3d.group("drive_rotor", wedge_1, wedge_3)


def rotor_body(name):
    piece = s3d.transform(wedge(f"{name}_piece"), y=1.25, z=2.17, rx=-60)
    return s3d.group(name, piece)


def wedge(name, w=4, d=10, h=8.66):
    triangle = s3d.extrude(name, s3d.poly([(h / 2, -d / 2), (h / 2, d / 2), (-h / 2, 0)]), w, both=True)
    return s3d.at(triangle, ry=90)
