import math

import sand3d as s3d


def tool_housing_alone():
    b0 = tool_housing_body()
    return s3d.assembly("tool_housing_alone", b0)


def tool_housing_body():
    return s3d.group(
        "tool_housing_body",
        s3d.transform(tool_housing("tool_housing"), x=0, y=0, z=20.43, rx=0, ry=0, rz=0),
    )


def tool_housing(
    name,
    w=104.8,
    d=25.09,
    h=40,
    edge_r=3,
    bore_d=1.67,
    recess_d=17.51,
    recess_depth=4.07,
    pitch=71.13,
    latch_w=6,
    latch_t=0.78,
):
    x0 = 1.1
    y0 = -0.22
    right = w / 2
    left = -right
    outline = s3d.poly(
        [
            (left + edge_r, -d / 2),
            (right - edge_r, -d / 2),
            s3d.tangent_arc((right, -d / 2 + edge_r)),
            (right, -d / 4),
            s3d.spline(
                [
                    (right, -d / 4),
                    (w * 0.46, -d * 0.03),
                    (w * 0.36, 0),
                    (w * 0.20, d * 0.41),
                    (w * 0.06, d * 0.495),
                    (-w * 0.08, d * 0.43),
                    (-w * 0.24, d * 0.13),
                    (-w * 0.40, 0),
                    (-w * 0.48, -d * 0.22),
                    (left, -d / 2 + edge_r),
                ]
            ),
            s3d.arc(center=(left + edge_r, -d / 2 + edge_r), r=edge_r, start=180, end=270),
        ]
    )
    body = s3d.extrude(name, outline, h, both=True)
    body = s3d.fillet(body, edge_r + 1, edges="top bottom")
    body = s3d.at(body, x=x0, y=y0)
    body = end_recesses(body, bore_d, recess_d, recess_depth, pitch, -9.41, h)
    return latch(
        body,
        w / 2 + x0 - edge_r - latch_w / 2,
        6.44 - latch_t / 2,
        latch_w,
        latch_t,
        h - 2 * (edge_r + 2),
    )


def end_recesses(ob, bore_d, recess_d, depth, pitch, y, h):
    top = s3d.Frame((1.125, y, h / 2))
    bottom = s3d.Frame((1.125, y, -h / 2), normal=(0, 0, -1))
    ob = s3d.hole(ob, recess_d, depth=depth, on=s3d.grid(2, 1, pitch, on=top))
    ob = s3d.hole(ob, recess_d, depth=depth, on=s3d.grid(2, 1, pitch, on=bottom))
    ob = s3d.hole(ob, bore_d, on=s3d.grid(2, 1, pitch, on=top))
    return ob


def latch(ob, x, y, w, t, h):
    tab = s3d.at(s3d.extrude("latch", s3d.rect(w, t), h, both=True), x=x, y=y)
    return s3d.join(ob, tab)
