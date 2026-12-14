import math

import sand3d as s3d


def valve_sleeve_alone():
    b0 = valve_sleeve_body()
    return s3d.assembly("valve_sleeve_alone", b0)


def valve_sleeve_body():
    return s3d.group(
        "valve_sleeve_body",
        s3d.transform(valve_sleeve("valve_sleeve"), x=0, y=0, z=79.38, rx=0, ry=0, rz=0),
    )


def valve_sleeve(
    name,
    height=158.75,
    outer_d=181.29,
    inner_d=162.21,
    taper=5.26,
    crown_r=12.7,
    inner_r=25.4,
    lid=6.35,
    bore_d=19.05,
    port_d=19.05,
    port_z=34.925,
    screw_pitch=63.5,
):
    bottom = -height / 2
    top = height / 2
    a = math.radians(taper)
    outer_center = top - crown_r
    inner_center = top - lid - inner_r
    outer_major = (
        outer_d / 2
        - (outer_center + crown_r * math.sin(a) - bottom) * math.tan(a)
        - crown_r * math.cos(a)
    )
    inner_major = (
        inner_d / 2
        - (inner_center + inner_r * math.sin(a) - bottom) * math.tan(a)
        - inner_r * math.cos(a)
    )
    profile = s3d.poly(
        [
            (inner_d / 2, bottom),
            (outer_d / 2, bottom),
            (outer_major + crown_r * math.cos(a), outer_center + crown_r * math.sin(a)),
            s3d.arc(center=(outer_major, outer_center), r=crown_r, start=taper, end=90),
            (0, top),
            (0, top - lid),
            (inner_major, top - lid),
            s3d.arc(center=(inner_major, inner_center), r=inner_r, start=90, end=taper),
            (inner_d / 2, bottom),
        ]
    )
    sleeve = s3d.revolve(name, profile)
    top_holes(sleeve, bore_d, lid, screw_pitch)
    radial_ports(sleeve, port_d, outer_d / 2, port_z)
    return sleeve


def top_holes(ob, bore_d, lid, pitch):
    s3d.hole(ob, bore_d, on=ob.face("top"), csk=(bore_d + 2 * lid, 119))
    s3d.hole(ob, lid, on=s3d.grid(2, 1, pitch, on=s3d.bbox(ob, "+Z")), csk=(2 * lid, 90))


def radial_ports(ob, diameter, radius, z):
    frames = s3d.ring(8, radius, on=s3d.Frame((0, 0, z)))
    return s3d.hole(ob, diameter, on=[f.turn(ry=90) for f in frames], depth=radius)
