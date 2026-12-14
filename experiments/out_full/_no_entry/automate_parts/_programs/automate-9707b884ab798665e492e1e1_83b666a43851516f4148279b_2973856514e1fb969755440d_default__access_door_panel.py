import math

import sand3d as s3d


def access_door_panel_alone():
    b0 = access_door_panel_body()
    return s3d.assembly("access_door_panel_alone", b0)


def access_door_panel_body():
    return s3d.group(
        "access_door_panel_body",
        s3d.transform(access_door_panel("access_door_panel"), x=0, y=0, z=303.3, rx=0, ry=0, rz=0),
    )


def access_door_panel(name, w=354, t=6.35, h=606.6):
    panel = s3d.at(s3d.extrude(name, s3d.rect(w, h), t, both=True), rx=90)
    turn = s3d.grid(1, 2, 0, 14).turn(rx=90)
    s3d.hole(panel, 4, on=turn.move(x=-w / 2 + 12, y=h / 2 - 38))
    s3d.hole(panel, 4, on=turn.move(x=-w / 2 + 12, y=-h / 2 + 38))
    pair = s3d.grid(1, 2, 0, 90).turn(rx=90)
    s3d.hole(panel, 4, on=pair.move(x=w / 2 - 20, y=45))
    return panel
