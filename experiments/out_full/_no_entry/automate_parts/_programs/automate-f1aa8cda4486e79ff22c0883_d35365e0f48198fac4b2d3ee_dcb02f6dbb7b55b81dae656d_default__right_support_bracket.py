import math

import sand3d as s3d


def right_support_bracket_alone():
    b0 = right_support_bracket_body()
    return s3d.assembly("right_support_bracket_alone", b0)


def right_support_bracket_body():
    return s3d.group(
        "right_support_bracket_body",
        s3d.transform(
            right_support_bracket("right_support_bracket"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0
        ),
    )


def right_support_bracket(
    name,
    w=155,
    d=108.92,
    t=15,
    rail=5,
    corner=5.5,
    tab=15,
    bore=7.5,
    lug_x=25.55,
    lug_y=40.46,
    web_x=57.48,
    web_y=-12.36,
    web_end=51.96,
    web_bottom=-19.93,
    lean=10,
):
    cx = w / 2 - corner
    cy = d / 2 - corner
    ex = cx + corner * math.cos(math.radians(lean))
    ey = cy - corner * math.sin(math.radians(lean))
    bx = ex - (ey + d / 2) * math.tan(math.radians(lean))
    ix = bx - rail * math.cos(math.radians(lean))
    iy = -d / 2 + rail * math.sin(math.radians(lean))
    inner_top = ix + (d / 2 - rail - iy) * math.tan(math.radians(lean))
    outline = s3d.poly(
        [
            (-w / 2, d / 2),
            (cx, d / 2),
            s3d.arc(center=(cx, cy), r=corner, start=90, end=-lean),
            (bx, -d / 2),
            (ix, iy),
            (inner_top, d / 2 - rail),
            (-w / 2 + tab, d / 2 - rail),
            (-w / 2 + tab, d / 2 - rail - bore),
            (-w / 2, d / 2 - rail - bore),
        ]
    )
    body = s3d.extrude(name, outline, t, both=True)
    lug = s3d.at(
        s3d.extrude("lug", s3d.rect(tab, tab), t, both=True), x=lug_x, y=d / 2 - rail - tab / 2
    )
    body = s3d.join(body, lug)
    web_width = tab + bore + rail / 2
    low_right = web_end + tab - bore / 1.5
    high_y = web_bottom + tab
    web = s3d.extrude(
        "diagonal",
        s3d.poly(
            [
                (web_end + web_bottom - (d / 2 - rail), d / 2 - rail),
                (low_right + high_y - (d / 2 - rail), d / 2 - rail),
                (low_right, high_y),
                (low_right + rail, high_y),
                (low_right, web_bottom),
                (web_end, web_bottom),
            ]
        ),
        t / 2,
        both=True,
    )
    body = s3d.join(body, web)
    body = drill_features(body, bore, lug_x, lug_y, web_x, web_y, w, d, rail, tab)
    return body


def drill_features(body, bore, lug_x, lug_y, web_x, web_y, w, d, rail, tab):
    s3d.hole(body, bore, on=(lug_x, lug_y))
    s3d.hole(body, bore, on=(web_x, web_y))
    s3d.hole(
        body,
        rail,
        on=s3d.bbox(body, "-Z").move(x=-w / 2 + tab / 2, y=-(d / 2 - tab / 2)),
        depth=rail,
    )
    return body
