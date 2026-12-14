import math
import sand3d as s3d


def yo_yo():
    yo_yo_shell = yo_yo_shell_body()
    bearing = spinning_bearing(yo_yo_shell, "bearing", z=12.68)
    return s3d.assembly("yo_yo", yo_yo_shell, bearing)


def spinning_bearing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bearing = s3d.at(bearing_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", bearing, frame, kind="continuous")
    return bearing


def yo_yo_shell_body():
    axle_piece = s3d.transform(axle("axle_piece"), x=0, y=0, z=12.68, rx=0, ry=0, rz=0)
    yo_yo_half_1 = s3d.transform(yo_yo_half("yo_yo_shell_yo_yo_half_1"), x=0, y=0, z=20.3, rx=180, ry=0, rz=0)
    yo_yo_half_2 = s3d.transform(yo_yo_half("yo_yo_shell_yo_yo_half_2"), x=0, y=0, z=5.06, rx=0, ry=0, rz=0)
    return s3d.group("yo_yo_shell", axle_piece, yo_yo_half_1, yo_yo_half_2)


def bearing_body(name):
    bearing_piece = s3d.transform(bearing_sleeve(f"{name}_piece"), x=0, y=0, z=0, rx=0, ry=0, rz=0)
    return s3d.group(name, bearing_piece)


def axle(name):
    return s3d.at(s3d.extrude(name, s3d.circle(2.54), 15.24, both=True))


def bearing_sleeve(name):
    ob = s3d.extrude(name, s3d.circle(3.56), 5.08, both=True)
    s3d.hole(ob, 2.54)
    return s3d.at(ob)


def yo_yo_half(name, diameter=50.8, height=10.16, bore_d=2.54, hub_d=7.62, recess_d=40.64):
    radius = recess_d / 2
    rim_r = height / 2
    wall = height / 4
    inner_top = diameter / 2 - wall * (1 + math.sqrt(2))
    diagonal = inner_top + wall
    delta = diagonal - radius
    inner_x = (delta + math.sqrt(2 * wall * wall - delta * delta)) / 2
    inner_z = delta - inner_x
    angle = math.degrees(math.atan2(inner_z, inner_x))
    outline = s3d.poly(
        [
            (0, -wall),
            (hub_d / 2, -wall),
            (hub_d / 2, wall),
            (inner_top, wall),
            (radius + inner_x, inner_z),
            s3d.arc(center=(radius, 0), r=wall, start=angle, end=-90),
            (radius, -rim_r),
            s3d.arc(center=(radius, 0), r=rim_r, start=-90, end=0),
            (radius, rim_r),
            (0, rim_r),
        ]
    )
    body = s3d.revolve(name, outline)
    return hub_bore(body, bore_d, rim_r)


def hub_bore(body, diameter, depth):
    return s3d.hole(body, diameter, depth=depth, on=body.face("top"))
