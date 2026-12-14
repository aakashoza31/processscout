import math

import sand3d as s3d


def display_panel_alone():
    b0 = display_panel_body()
    return s3d.assembly("display_panel_alone", b0)


def display_panel_body():
    return s3d.group(
        "display_panel_body",
        s3d.transform(display_panel("display_panel"), x=0, y=0, z=460.5, rx=0, ry=0, rz=0),
    )


def display_panel(name, w=674, d=30, h=921):
    web = s3d.extrude(name, s3d.rect(w, d / 2), h, both=True)
    end_depth = d / 4
    end_width = w
    end_height = h / 22
    top = s3d.at(
        s3d.extrude("end", s3d.rect(end_width, end_depth), end_height, both=True),
        y=-d / 4,
        z=h / 2 - end_height / 2,
    )
    bottom = s3d.at(s3d.copy(top), z=-h / 2 + end_height / 2)
    s3d.join(web, top, bottom)
    return web
