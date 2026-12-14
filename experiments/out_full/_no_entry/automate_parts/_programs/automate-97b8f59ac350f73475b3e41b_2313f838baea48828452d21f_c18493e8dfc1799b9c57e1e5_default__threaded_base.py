import math

import sand3d as s3d


def threaded_base_alone():
    b0 = threaded_base_body()
    return s3d.assembly("threaded_base_alone", b0)


def threaded_base_body():
    return s3d.group(
        "threaded_base_body",
        s3d.transform(threaded_base("threaded_base"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def threaded_base(name, d=254.51, h=25.4, thread_d=251.46, pitch=8.51, bore_d=216.41):
    base = s3d.extrude(name, s3d.circle(d), h)
    groove_height = 2.03
    for level in (4.19, 12.7, 21.21):
        outer = s3d.at(
            s3d.extrude("groove_outer", s3d.circle(d), groove_height, both=True), z=level
        )
        inner = s3d.at(
            s3d.extrude("groove_inner", s3d.circle(thread_d), groove_height + 0.02, both=True),
            z=level,
        )
        s3d.cut(outer, inner)
        s3d.cut(base, outer)
    recess = s3d.at(s3d.extrude("recess", s3d.circle(bore_d), 8.89), z=0)
    s3d.cut(base, recess)
    hole_d = 5
    group_pitch = 41.5
    group_offset = 59.5
    s3d.hole(base, hole_d, on=s3d.grid(2, 2, group_pitch, group_pitch).move(x=-group_offset))
    s3d.hole(base, hole_d, on=s3d.grid(2, 2, group_pitch, group_pitch).move(x=group_offset))
    return s3d.at(base, z=-h / 2)
