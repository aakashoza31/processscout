import math

import sand3d as s3d


def cup_alone():
    b0 = cup_body()
    return s3d.assembly("cup_alone", b0)


def cup_body():
    return s3d.group(
        "cup_body",
        s3d.transform(cup("cup"), x=0, y=0, z=44, rx=0, ry=0, rz=0),
    )


def cup(
    name,
    width=153.03,
    depth=130.1,
    height=88,
    rim_d=120.2,
    base_d=54,
    sphere_d=112.78,
    sphere_z=37.39,
    axis_x=-11.46,
    handle_x=50.54,
    handle_z=1,
    handle_d=48,
    handle_bore=40,
    handle_t=6,
):
    r = rim_d / 2
    z = height / 2
    sr = sphere_d / 2
    end_angle = math.degrees(math.asin((z - sphere_z) / sr))
    outline = s3d.poly(
        [
            (0, -z),
            (base_d / 2, -z),
            s3d.spline(
                [(base_d / 2, -z), (base_d / 2 + 7, -z + 4), (r - 8, -10), (r - 1, 18), (r, z)],
                tangents=((1, 0), (0, 1)),
            ),
            (sr * math.cos(math.radians(end_angle)), z),
            s3d.arc(center=(0, sphere_z), r=sr, start=end_angle, end=-90),
            (0, -z),
        ]
    )
    bowl = s3d.at(s3d.revolve(name, outline), x=axis_x)
    return add_handle(bowl, handle_x, handle_z, handle_d, handle_bore, handle_t)


def add_handle(bowl, x, z, d, bore, t):
    path = s3d.arc(r=(d + bore) / 4, start=-105, end=105)
    handle = s3d.extrude("handle", s3d.stroke(path, (d - bore) / 2), t, both=True)
    handle = s3d.at(handle, rx=90, x=x, z=z)
    return s3d.join(bowl, handle)
