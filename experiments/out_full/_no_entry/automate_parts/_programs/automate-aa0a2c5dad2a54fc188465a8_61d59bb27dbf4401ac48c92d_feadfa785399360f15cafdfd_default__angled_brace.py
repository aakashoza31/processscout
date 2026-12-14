import math

import sand3d as s3d


def angled_brace_alone():
    b0 = angled_brace_body()
    return s3d.assembly("angled_brace_alone", b0)


def angled_brace_body():
    return s3d.group(
        "angled_brace_body",
        s3d.transform(angled_brace("angled_brace"), x=0, y=0, z=280.16, rx=0, ry=0, rz=0),
    )


def angled_brace(name, w=446.04, t=25.4, h=560.32, lean=33.3):
    angle = math.radians(lean)
    stock_width = (w - h * math.tan(angle)) / math.cos(angle)
    toe_run = stock_width * math.cos(angle)
    toe_rise = stock_width * math.sin(angle)
    top_run = stock_width / math.cos(angle)
    outline = s3d.poly(
        [
            (-w / 2, -h / 2 + toe_rise),
            (-w / 2 + toe_run, -h / 2),
            (w / 2, h / 2),
            (w / 2 - top_run, h / 2),
        ]
    )
    brace = s3d.extrude(name, outline, t, both=True)
    return s3d.at(brace, rx=90)
