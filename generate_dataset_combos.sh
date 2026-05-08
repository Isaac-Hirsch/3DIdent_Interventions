#! /usr/bin/bash

blender=BLENDER_PATH
output_folder=Generated_Data

intervention_samples=20000
position_std=0.05
concurrent_batches=5

regenerate_latents=0
while [[ $# -gt 0 ]]; do
    case "$1" in
        -r|--regenerate-latents)
            regenerate_latents=1
            shift
            ;;
        *)
            echo "Unknown option: $1"
            echo "Usage: $0 [-r|--regenerate-latents]"
            exit 1
            ;;
    esac
done

folder=obj-sl

if [[ $regenerate_latents -eq 1 ]]; then
    python generate_dataset_latent.py --output-folder=$output_folder/$folder --n-points=$intervention_samples \
        --position_std=$position_std --hue-object --hue-spotlight
fi

for (( batch=0 ; batch<$concurrent_batches ; batch++));
do
    $blender --background --python generate_clevr_dataset_images.py -- \
        --output-folder=$output_folder/$folder --n-batches $concurrent_batches --batch-index $[$batch - 1] --use-gpu &
done
wait

folder=sl-bg

if [[ $regenerate_latents -eq 1 ]]; then
    python generate_dataset_latent.py --output-folder=$output_folder/$folder --n-points=$intervention_samples \
        --position_std=$position_std --hue-spotlight --hue-background
fi

for (( batch=0 ; batch<$concurrent_batches ; batch++));
do
    $blender --background --python generate_clevr_dataset_images.py -- \
        --output-folder=$output_folder/$folder --n-batches $concurrent_batches --batch-index $[$batch - 1] --use-gpu &
done
wait


folder=obj-bg

if [[ $regenerate_latents -eq 1 ]]; then
    python generate_dataset_latent.py --output-folder=$output_folder/$folder --n-points=$intervention_samples \
        --position_std=$position_std --hue-object --hue-background
fi

for (( batch=0 ; batch<$concurrent_batches ; batch++));
do
    $blender --background --python generate_clevr_dataset_images.py -- \
        --output-folder=$output_folder/$folder --n-batches $concurrent_batches --batch-index $[$batch - 1] --use-gpu &
done
wait
