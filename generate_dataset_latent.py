"""
Generates the latents for the Aragam lab's 3DIdent dataset. Positions are fixed,
angles are the observational variables, and color/materials are the intervenables.
"""

import os
import numpy as np
import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--n-points", default=1000000, type=int,
                        help="number of latents to sample")
    parser.add_argument("--n-objects", default=1, type=int,
                        help="number of objects in the scene. Currently only 1 object is supported")
    parser.add_argument("--output-folder", required=True, type=str,
                        help="output folder for the latents")
    parser.add_argument("--seed", default=1337, type=int,
                        help="random seed for sampling")
    
    parser.add_argument("--position_std", default=0.1, type=float,
                             help="standard deviation for the position noise")

    # Interventions
    parser.add_argument("--hue-object", action="store_true", default=False,
                        help="Whether to intervene on the hue of the object")   
    parser.add_argument("--hue-spotlight", action="store_true", default=False,
                        help="Whether to intervene on the hue of the spotlight")
    parser.add_argument("--hue-background", action="store_true", default=False,
                        help="Whether to intervene on the hue of the background")

    args = parser.parse_args()

    print(args)

    os.makedirs(args.output_folder, exist_ok=True)
    np.random.seed(args.seed)

    """
    render internally assumes the variables form these value ranges:
    
    per object:
        0. x position in [-3, -3]
        1. y position in [-3, -3]
        2. z position in [-3, -3]
        3. alpha rotation in [0, 2pi]
        4. beta rotation in [0, 2pi]
        5. gamma rotation in [0, 2pi]
        6. theta spot light in [0, 2pi]
        7. hue object in [0, 2pi]
        8. hue spot light in [0, 2pi]
    
    per scene:
        9. hue background in [0, 2pi]
    """

    n_angular_variables = args.n_objects * 6 + 1
    n_non_angular_variables = args.n_objects * 3

    raw_latents = np.zeros(
        (args.n_points, n_angular_variables + n_non_angular_variables)
    )

    position_indicies = np.array(
        [i for i in range(n_angular_variables + n_non_angular_variables - 1) if i % 9 < 3],
        dtype=int)
    
    rotation_indicies = np.array(
        [i for i in range(n_angular_variables + n_non_angular_variables - 1) if 3 <= i % 9 < 7 ],
        dtype=int)
    
    color_indicies = np.array(
        [i for i in range(n_angular_variables + n_non_angular_variables - 1) if 7 <= i % 9 < 9]
        + [n_angular_variables + n_non_angular_variables - 1], dtype=int)
    
    hue_object_indicies = np.array(
        [i for i in range(n_angular_variables + n_non_angular_variables - 1) if i == 7],
        dtype=int)
    hue_spotlight_indicies = np.array(
        [i for i in range(n_angular_variables + n_non_angular_variables - 1) if i == 8],
        dtype=int)
    hue_background_indicies = np.array([n_angular_variables + n_non_angular_variables - 1], dtype=int)

    # Position is fixed
    raw_latents[:, position_indicies] = np.random.normal(
        loc=0.5, scale=args.position_std, size=(args.n_points, len(position_indicies))
    )
    raw_latents[:, position_indicies] = np.clip(
        raw_latents[:, position_indicies], 0.0, 1.0
    )

    # Rotations are the observational variables
    raw_latents[:, rotation_indicies] = np.random.rand(args.n_points, len(rotation_indicies))

    # Color is the intervenable
    if args.hue_object:
        obj_min = 0.6
        obj_max = 0.9
    else:
        obj_min = 0.1
        obj_max = 0.4
    
    raw_latents[:, hue_object_indicies] = np.random.uniform(
        obj_min, obj_max, size=(args.n_points, len(hue_object_indicies))
    )

    if args.hue_spotlight:
        spotlight_min = 0.6
        spotlight_max = 0.9
    else:
        spotlight_min = 0.1
        spotlight_max = 0.4

    raw_latents[:, hue_spotlight_indicies] = np.random.uniform(
        spotlight_min, spotlight_max, size=(args.n_points, len(hue_spotlight_indicies))
    )

    if args.hue_background:
        background_min = 0.6
        background_max = 0.9
    else:
        background_min = 0.1
        background_max = 0.4

    raw_latents[:, hue_background_indicies] = np.random.uniform(
        background_min, background_max, size=(args.n_points, len(hue_background_indicies))
    )

    np.save(os.path.join(args.output_folder, "raw_latents.npy"), raw_latents)

    latents = raw_latents.copy()
    latents[:, position_indicies] = 3 - 6 * latents[:, position_indicies]
    latents[:, rotation_indicies] = 2 * np.pi * latents[:, rotation_indicies]
    latents[:, color_indicies] = 2 * np.pi * latents[:, color_indicies]
    
    np.save(os.path.join(args.output_folder, "latents.npy"), latents)

if __name__ == "__main__":
    main()
