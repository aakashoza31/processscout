import math

import sand3d as s3d


def spinner_body_alone():
    b0 = spinner_body_body()
    return s3d.assembly("spinner_body_alone", b0)


def spinner_body_body():
    return s3d.group(
        "spinner_body_body",
        s3d.transform(spinner_body("spinner_body"), x=0, y=0, z=5.5, rx=0, ry=0, rz=0),
    )


def spinner_body(
    name,
    diameter=89,
    thickness=11,
    arc_d=92.48,
    offset=13.24,
    notch_d=19.59,
    notch_x=14.64,
    notch_y=40.22,
    bolt_d=8,
    pitch=38,
    bore=22,
    recess=62,
    depth=4,
    hub=27,
    hub_height=2.05,
    crown=69.77,
    cone_angle=70,
):
    outline = spinner_sector(arc_d / 2, offset, notch_d / 2, notch_x, notch_y)
    sector = s3d.extrude(name, outline, thickness, both=True)
    copies = s3d.at(sector, on=s3d.ring(5, 0))
    plate = s3d.join(copies[0], copies[1:])
    plate = conical_rim(plate, diameter, thickness, crown, cone_angle)
    s3d.hole(plate, bolt_d, on=s3d.ring(5, pitch, start=90))
    s3d.hole(plate, bore)
    recess_ring(plate, recess, hub, depth, plate.face("top"))
    recess_ring(plate, recess, hub, depth, plate.face("bottom"))
    s3d.pocket(
        plate, s3d.circle(hub), depth=depth - hub_height, on=s3d.local(plate, z=thickness / 2)
    )
    s3d.pocket(
        plate,
        s3d.circle(hub),
        depth=depth - hub_height,
        on=s3d.local(plate, z=-thickness / 2, rx=180),
    )
    return plate


def spinner_sector(radius, offset, notch_r, nx, ny):
    step = 360 / 5
    cx = offset * math.cos(math.radians(step))
    cy = -offset * math.sin(math.radians(step))
    a = circle_cross(offset, 0, radius, nx, ny, notch_r, 1)
    b = circle_cross(cx, cy, radius, nx, ny, notch_r, 1)
    bx = b[0] * math.cos(math.radians(step)) - b[1] * math.sin(math.radians(step))
    by = b[0] * math.sin(math.radians(step)) + b[1] * math.cos(math.radians(step))
    start = math.degrees(math.atan2(by, bx - offset))
    end = math.degrees(math.atan2(a[1], a[0] - offset))
    ns = math.degrees(math.atan2(a[1] - ny, a[0] - nx))
    ne = math.degrees(math.atan2(b[1] - ny, b[0] - nx))
    if ne < ns:
        ne += 360
    return s3d.poly(
        [
            (0, 0),
            (bx, by),
            s3d.arc(center=(offset, 0), r=radius, start=start, end=end),
            s3d.arc(center=(nx, ny), r=notch_r, start=ns, end=ne),
            (0, 0),
        ]
    )


def circle_cross(x, y, r, nx, ny, nr, side):
    dx, dy = nx - x, ny - y
    distance = math.hypot(dx, dy)
    along = (r * r - nr * nr + distance * distance) / (2 * distance)
    across = math.sqrt(r * r - along * along) * side
    return (x + (along * dx - across * dy) / distance, y + (along * dy + across * dx) / distance)


def recess_ring(ob, diameter, hub, depth, frame):
    tool = s3d.extrude("annular_recess", s3d.circle(diameter), depth)
    s3d.hole(tool, hub)
    return s3d.cut(ob, s3d.at(tool, on=frame, rx=180))


def conical_rim(ob, diameter, thickness, crown, angle):
    half = thickness / 2
    shoulder = half - (diameter - crown) / 2 / math.tan(math.radians(angle))
    tool = s3d.revolve(
        "rim_envelope",
        s3d.poly(
            [
                (0, -half),
                (crown / 2, -half),
                (diameter / 2, -shoulder),
                (diameter / 2, shoulder),
                (crown / 2, half),
                (0, half),
            ]
        ),
    )
    return s3d.intersect(ob, tool)
