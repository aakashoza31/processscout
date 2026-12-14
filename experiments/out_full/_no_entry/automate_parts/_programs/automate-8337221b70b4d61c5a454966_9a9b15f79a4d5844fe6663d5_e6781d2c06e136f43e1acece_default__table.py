import math

import sand3d as s3d


def table_alone():
    b0 = table_body()
    return s3d.assembly("table_alone", b0)


def table_body():
    return s3d.group(
        "table_body",
        s3d.transform(table("table"), x=0, y=0, z=375, rx=0, ry=0, rz=0),
    )


def table(name, w=1800, d=900, h=750, top_t=25, leg_d=60, leg_len=725, leg_y=390):
    leg_x = w / 2 - leg_d / 2
    top = s3d.at(s3d.extrude("top", s3d.rect(w, d), top_t, both=True), z=h / 2 - top_t / 2)
    legs = s3d.at(
        s3d.cylinder("leg", leg_d, leg_len), on=s3d.grid(2, 2, 2 * leg_x, 2 * leg_y), z=-leg_len / 2
    )
    s3d.join(top, legs)
    return top
