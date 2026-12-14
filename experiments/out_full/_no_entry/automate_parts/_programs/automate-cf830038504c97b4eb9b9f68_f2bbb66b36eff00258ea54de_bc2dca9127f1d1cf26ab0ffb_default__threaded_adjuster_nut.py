import math

import sand3d as s3d


def threaded_adjuster_nut_alone():
    b0 = threaded_adjuster_nut_body()
    return s3d.assembly("threaded_adjuster_nut_alone", b0)


def threaded_adjuster_nut_body():
    return s3d.group(
        "threaded_adjuster_nut_body",
        s3d.transform(
            threaded_adjuster_nut("threaded_adjuster_nut"), x=0, y=0, z=29.4, rx=0, ry=0, rz=0
        ),
    )


def threaded_adjuster_nut(name, across=29.33, height=57.15, bore=15.75, thread_d=19.05, pitch=2.3):
    body = s3d.extrude(name, s3d.polygon(6, across), height, both=True)
    body = s3d.at(body, rz=90)
    s3d.hole(body, bore, depth=height)
    tool = s3d.at(s3d.thread("thread_tool", thread_d, height, pitch), z=-height / 2)
    body = s3d.cut(body, tool)
    return body
