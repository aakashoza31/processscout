import math
import sand3d as s3d


def flanged_bearing():
    shaft = shaft_body()
    housing = bearing_mount(shaft, "housing", x=0.05, y=33.97, z=57.55, rx=-90)
    return s3d.assembly("flanged_bearing", shaft, housing)


def shaft_body():
    drive_shaft_piece = drive_shaft("drive_shaft_piece")
    drive_shaft_piece = s3d.transform(drive_shaft_piece, x=0.05, y=-23.53, z=57.55, rx=180)
    return s3d.group("shaft", drive_shaft_piece)


def bearing_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    housing = s3d.at(housing_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", housing, frame, kind="continuous")
    return housing


def housing_body(name):
    housing_piece = bearing_housing(f"{name}_piece")
    housing_piece = s3d.transform(housing_piece, x=0, y=0, z=-21.5, rx=90)
    return s3d.group(name, housing_piece)


def drive_shaft(
    name,
    bore=25,
    small_bore=13,
    body_d=33,
    flange_d=40,
    length=43,
    flange_t=7,
    recess_depth=10,
    nose_chamfer=1,
    bore_chamfer=0.5,
):
    end = length / 2
    shoulder = -end + flange_t
    shaft = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, -end),
                (flange_d / 2, -end),
                (flange_d / 2, shoulder),
                (body_d / 2, shoulder),
                (body_d / 2, end - nose_chamfer),
                (body_d / 2 - nose_chamfer, end),
                (0, end),
            ]
        ),
    )
    shaft = s3d.at(shaft, rx=-90)
    return shaft_bores(shaft, small_bore, bore, length, recess_depth, bore_chamfer)


def shaft_bores(shaft, small_bore, bore, length, recess_depth, bore_chamfer):
    s3d.hole(shaft, small_bore, on=s3d.Frame((0, length / 2, 0), normal=(0, 1, 0)))
    s3d.hole(
        shaft,
        bore,
        on=s3d.Frame((0, -length / 2, 0), normal=(0, -1, 0)),
        depth=recess_depth,
        csk=(bore + 2 * bore_chamfer, 90),
    )
    return shaft


def bearing_housing(
    name,
    d=115,
    length=65,
    bore=50,
    rear_bore=33,
    middle_bore=40,
    lip_bore=60,
    rear_depth=11,
    middle_depth=7,
    lip_depth=2,
    bolt_d=10.3,
    bolt_radius=40,
    bolt_depth=28.88,
    radial_d=10,
    radial_y=-12.5,
    radial_depth=14,
    flat_z=50,
    flat_depth=10,
):
    body = s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)
    body = axial_bores(body, length, bore, rear_bore, middle_bore, lip_bore, rear_depth, middle_depth, lip_depth)
    front = s3d.Frame((0, length / 2, 0), normal=(0, 1, 0), up=(0, 0, 1))
    body = s3d.hole(body, bolt_d, depth=bolt_depth, on=s3d.ring(4, bolt_radius, start=45, on=front))
    body = radial_drills(body, d, radial_d, radial_y, radial_depth)
    flat = s3d.at(s3d.box("flat", d, flat_depth, d / 2 - flat_z), y=(length - flat_depth) / 2, z=flat_z)
    body = s3d.cut(body, flat, s3d.transform(s3d.copy(flat), mirror="z"))
    return body


def axial_bores(body, length, bore, rear_bore, middle_bore, lip_bore, rear_depth, middle_depth, lip_depth):
    rear = s3d.Frame((0, -length / 2, 0), normal=(0, -1, 0))
    front = s3d.Frame((0, length / 2, 0), normal=(0, 1, 0))
    body = s3d.hole(body, rear_bore, on=rear)
    body = s3d.hole(body, middle_bore, depth=length - rear_depth, on=front)
    body = s3d.hole(body, bore, depth=length - rear_depth - middle_depth, on=front)
    return s3d.hole(body, lip_bore, depth=lip_depth, on=front, csk=(lip_bore + 1, 90))


def radial_drills(body, d, drill_d, y, depth):
    axis = s3d.Frame((0, y, 0), normal=(0, 1, 0))
    frames = s3d.ring(4, d / 2, on=axis).turn(ry=90)
    return s3d.hole(body, drill_d, depth=depth, on=frames)
