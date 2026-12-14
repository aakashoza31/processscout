import math

import sand3d as s3d


def bushing_housing_alone():
    b0 = bushing_housing_body()
    return s3d.assembly("bushing_housing_alone", b0)


def bushing_housing_body():
    return s3d.group(
        "bushing_housing_body",
        s3d.transform(bushing_housing("bushing_housing"), x=0, y=0, z=15.88, rx=0, ry=0, rz=0),
    )


def bushing_housing(name, width=16.5, height=31.75, bore=10, counterbore=13.5):
    lower_depth = 2
    upper_bore_depth = height - lower_depth
    body = s3d.extrude(name, s3d.circle(width), height, both=True)
    s3d.hole(body, counterbore, depth=upper_bore_depth, on=s3d.local(body, z=lower_depth / 2))
    s3d.hole(body, bore, depth=lower_depth, on=s3d.local(body, z=-height / 2))
    return body
