import math
import sand3d as s3d


def centrifugal_blower():
    blower_housing = blower_housing_body()
    impeller_rotor = blower_wheel(blower_housing, "impeller_rotor", x=3.4, z=32.5)
    return s3d.assembly("centrifugal_blower", blower_housing, impeller_rotor)


def blower_wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    impeller_rotor = s3d.at(impeller_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", impeller_rotor, frame, kind="continuous")
    return impeller_rotor


def blower_housing_body():
    fan_guard_piece = fan_guard("fan_guard")
    fan_guard_piece = s3d.transform(fan_guard_piece, x=-3.46, y=0, z=47.65, rx=0, ry=0, rz=0)
    return s3d.group("blower_housing", fan_guard_piece)


def impeller_rotor_body(name):
    impeller_rotor_piece = impeller(f"{name}_piece")
    impeller_rotor_piece = s3d.transform(impeller_rotor_piece, x=-2.83, y=0, z=-15, rx=0, ry=0, rz=0)
    return s3d.group(name, impeller_rotor_piece)


def fan_guard(
    name,
    width=122.7,
    diameter=139.4,
    height=30.3,
    axis_x=6.86,
    hub_bore=24.24,
    counterbore=37.37,
    window_outer=85,
    window_inner=47.59,
    bolt_pitch=62,
    vent_length=18,
    vent_width=6,
    groove_depth=4,
):
    radius = diameter / 2
    body = s3d.at(s3d.extrude(name, s3d.circle(diameter), height, both=True), x=axis_x)
    limit = s3d.at(
        s3d.extrude("flat", s3d.rect(width, diameter), height + 2, both=True),
        x=axis_x - radius + width / 2,
    )
    s3d.intersect(body, limit)
    annular_windows(body, axis_x, window_inner / 2, window_outer / 2, height, 5)
    vent_ring(body, axis_x, diameter, vent_length, vent_width, height)
    s3d.hole(body, hub_bore, on=body.face("top").move(x=axis_x), cbore=(counterbore, 8.09))
    s3d.hole(
        body,
        5,
        on=s3d.ring(3, bolt_pitch / 2, start=60, on=s3d.Frame((axis_x, 0, height / 2))),
        depth=height - 5,
        csk=(13.71, 90),
    )
    rim_groove(body, axis_x, radius, groove_depth, height)
    s3d.fillet(body, 1, edges="top")
    return body


def annular_windows(body, cx, ri, ro, height, floor):
    angle = 80
    profile = s3d.poly(
        [
            (ri, 0),
            (ro, 0),
            s3d.arc(center=(0, 0), r=ro, start=0, end=angle),
            (ri * math.cos(math.radians(angle)), ri * math.sin(math.radians(angle))),
            s3d.arc(center=(0, 0), r=ri, start=angle, end=0),
        ],
        fillet=2,
    )
    tool = s3d.extrude("window", profile, height - floor)
    s3d.cut(
        body,
        s3d.at(tool, on=s3d.ring(3, 0, start=-angle / 2, on=s3d.Frame((cx, 0, -height / 2 + floor)))),
    )


def vent_ring(body, cx, diameter, length, width, height):
    count = 18
    phase = 180 / count
    pitch_radius = diameter * 0.405
    tilt = math.degrees(math.atan(2 * pitch_radius * math.tan(math.radians(phase)) / height))
    tool = s3d.extrude("vent", s3d.slot(length, width), height * 2, both=True)
    tool = s3d.at(tool, rx=tilt)
    s3d.cut(body, s3d.at(tool, on=s3d.ring(count, pitch_radius, start=phase, on=s3d.Frame((cx, 0, 0)))))


def rim_groove(body, cx, radius, depth, height):
    tool = s3d.revolve(
        "rim_groove",
        s3d.poly(
            [
                (radius + 1, -height / 2 + 5),
                (radius - depth, -height / 2 + 8),
                (radius - depth, -height / 2 + 10),
                (radius + 1, -height / 2 + 12),
            ],
            fillet=1,
        ),
    )
    s3d.cut(body, s3d.at(tool, x=cx))


def impeller(
    name,
    outer_d=137.6,
    hub_d=60,
    bore_d=16.6,
    height=30,
    wall=3,
    vane_t=2.4,
    sweep=36,
    opening=60,
    cutoff=53,
    axis_x=2.83,
    rim_r=1,
):
    hub = s3d.extrude(name, s3d.circle(hub_d), height, both=True)
    hub = s3d.hole(hub, bore_d)
    hub = s3d.fillet(hub, rim_r, edges="top bottom")
    shroud = s3d.revolve(
        "shroud",
        [
            (outer_d / 2 - wall, -height / 2),
            (outer_d / 2, -height / 2),
            (outer_d / 2, height / 2),
            (outer_d / 2 - wall, height / 2),
        ],
        angle=360 - opening,
    )
    shroud = s3d.at(shroud, rz=opening / 2)
    blades = twisted_vanes(outer_d, hub_d, height, vane_t, sweep)
    result = s3d.join(hub, shroud, blades)
    tool = s3d.at(s3d.box("opening trim", outer_d, outer_d * 2, height * 2), x=cutoff + outer_d / 2, z=-height)
    result = s3d.cut(result, tool)
    return s3d.at(result, x=axis_x)


def twisted_vanes(outer_d, hub_d, height, thickness, sweep):
    profile = s3d.poly(
        [
            (hub_d / 2 - thickness, -thickness / 2),
            (outer_d / 2, -thickness / 2),
            (outer_d / 2, thickness / 2),
            (hub_d / 2 - thickness, thickness / 2),
        ]
    )
    vane = s3d.extrude("vane", profile, height - 2, twist=sweep, both=True)
    vane = s3d.at(vane, rz=-sweep / 2)
    return s3d.at(vane, on=s3d.ring(round(360 / sweep), 0))
