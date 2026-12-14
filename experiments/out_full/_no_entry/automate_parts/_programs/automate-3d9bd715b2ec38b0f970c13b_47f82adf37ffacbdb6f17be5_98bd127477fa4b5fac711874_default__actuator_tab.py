import math

import sand3d as s3d


def actuator_tab_alone():
    b0 = actuator_tab_body()
    return s3d.assembly("actuator_tab_alone", b0)


def actuator_tab_body():
    return s3d.group(
        "actuator_tab_body",
        s3d.transform(actuator_tab("actuator_tab"), x=0, y=0, z=17.14, rx=0, ry=0, rz=0),
    )


def actuator_tab(
    name,
    width=10.16,
    depth=11.67,
    height=34.29,
    radius=1.27,
    front=3.30,
    heel=-0.78,
    knee_height=-9.14,
    shoulder=9.87,
    notch=12.07,
    lip=15.88,
    back_top=14.82,
):
    outline = tab_outline(
        depth, height, radius, front, heel, knee_height, shoulder, notch, lip, back_top
    )
    return s3d.extrude(name, outline, width, both=True, on=s3d.Frame(normal=(1, 0, 0)))


def tab_outline(depth, height, radius, front, heel, knee_height, shoulder, notch, lip, back_top):
    tip = front + radius
    back_round = heel + radius
    return s3d.poly(
        [
            (heel, -height / 2),
            (front, -height / 2),
            (front, shoulder),
            s3d.arc(center=(front - radius, shoulder), r=radius, start=0, end=60),
            s3d.arc(center=(front, notch), r=radius, start=240, end=120),
            (tip - radius / 2, lip - radius - radius / 2),
            s3d.arc(center=(tip, lip), r=radius, start=270, end=450),
            (back_round, height / 2),
            s3d.arc(center=(back_round, lip), r=radius, start=90, end=180),
            (heel, back_top),
            (-depth / 2, knee_height),
            (heel, -height / 2),
        ]
    )
