This is dir for learning how to use blender.

I decided to use json to store annotation.

example:

``` json
{
    "image": "0001.png",
    "width": 1000,
    "height": 700,
    "objects": [
        {
            "name": "Plate",
            "yaw_deg": 30.0;
            "keypoints": [
                {
                    "name": "dot1",
                    "x": ...,
                    "y": ...,
                    "depth": ...,
                }
            ]
        }
    ]
}
```
