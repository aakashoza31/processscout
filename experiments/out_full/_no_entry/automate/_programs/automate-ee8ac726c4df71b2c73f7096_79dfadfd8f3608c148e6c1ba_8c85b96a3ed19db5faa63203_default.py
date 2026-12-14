import sand3d as s3d
import math


def rotating_cylinder_assembly():
    internal_support = internal_support_body()
    camera_mount = camera_bracket(internal_support, "camera_mount", y=-141.05, z=110, rx=-90)
    external_shell_body = housing(camera_mount, "external_shell_body", z=3)
    end_cap = cap(external_shell_body, "end_cap", z=275)
    rotating_platform = platform(end_cap, "rotating_platform", z=1, rx=180)
    return s3d.assembly(
        "rotating_cylinder_assembly", internal_support, camera_mount, external_shell_body, end_cap, rotating_platform
    )


def camera_bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    camera_mount = s3d.at(camera_mount_body(name), on=frame)
    s3d.joint(f"{name}_spin", camera_mount, frame, kind="continuous")
    return camera_mount


def housing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    external_shell = s3d.at(external_shell_body(name), on=frame)
    s3d.joint(f"{name}_spin", external_shell, frame, kind="continuous")
    return external_shell


def cap(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    end_cap = s3d.at(end_cap_body(name), on=frame)
    s3d.joint(f"{name}_spin", end_cap, frame, kind="continuous")
    return end_cap


def platform(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_platform = s3d.at(rotating_platform_body(name), on=frame)
    s3d.joint(f"{name}_spin", rotating_platform, frame, kind="continuous")
    return rotating_platform


def internal_support_body():
    support_sleeve_piece = s3d.transform(
        tube("support_sleeve_piece", d=198, length=270, bore=194), x=0, y=-6.05, z=110, rx=90
    )
    return s3d.group("internal_support_body", support_sleeve_piece)


def camera_mount_body(name):
    camera_mount_piece = s3d.transform(camera_mount_plate(f"{name}_piece"), x=0, y=0, z=0.5)
    return s3d.group(name, camera_mount_piece)


def external_shell_body(name):
    external_shell_body_piece = s3d.transform(tube(f"{name}_piece", d=214, length=275, bore=210), x=0, y=0, z=137.5)
    return s3d.group(name, external_shell_body_piece)


def end_cap_body(name):
    end_cap_piece = s3d.transform(end_cap_ring(f"{name}_piece"), x=0, y=0, z=3)
    return s3d.group(name, end_cap_piece)


def rotating_platform_body(name):
    rotating_platform_piece = s3d.transform(tube(f"{name}_piece", d=200, length=5, bore=45), x=0, y=0, z=2.5)
    return s3d.group(name, rotating_platform_piece)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def end_cap_ring(name, d=220, bore_d=214, h=6):
    r = d / 2
    lip = bore_d / 2
    inner = (d - 36) / 2
    body = s3d.revolve(name, [(inner, -h / 2), (r, -h / 2), (r, h / 6), (lip, h / 6), (lip, h / 2), (inner, h / 2)])
    return body


def camera_mount_plate(
    name,
    diameter=220,
    thickness=5,
    outer_bore=214,
    outer_shaft=210,
    inner_bore=198,
    inner_shaft=194,
    groove_depth=3,
    hole_d=8,
    countersink_d=18,
):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    groove_bottom = thickness / 2 - groove_depth
    outer_groove = s3d.cut(
        s3d.cylinder("outer groove", outer_bore, groove_depth), s3d.cylinder("outer core", outer_shaft, groove_depth)
    )
    inner_groove = s3d.cut(
        s3d.cylinder("inner groove", inner_bore, groove_depth), s3d.cylinder("inner core", inner_shaft, groove_depth)
    )
    outer_groove = s3d.at(outer_groove, z=groove_bottom)
    inner_groove = s3d.at(inner_groove, z=groove_bottom)
    s3d.cut(plate, outer_groove, inner_groove)
    s3d.hole(plate, hole_d, csk=(countersink_d, 90))
    return plate
