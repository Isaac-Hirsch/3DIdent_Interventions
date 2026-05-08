#! /usr/bin/bash

blender=BLENDER_PATH
output_folder=Generated_Data

obs_samples=100000
intervention_samples=50000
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

# OBS

folder=obs

if [[ $regenerate_latents -eq 1 ]]; then
    python generate_dataset_latent.py --output-folder=$output_folder/$folder --n-points=$obs_samples \
        --position_std=$position_std
fi

for (( batch=0 ; batch<$concurrent_batches ; batch++));
do
    echo $batch
    $blender --background --python generate_clevr_dataset_images.py -- \
        --output-folder=$output_folder/$folder --n-batches $concurrent_batches --batch-index $[$batch - 1] --use-gpu &
done
wait

folder=obj

if [[ $regenerate_latents -eq 1 ]]; then
    python generate_dataset_latent.py --output-folder=$output_folder/$folder --n-points=$intervention_samples \
        --position_std=$position_std --hue-object
fi

for (( batch=0 ; batch<$concurrent_batches ; batch++));
do
    $blender --background --python generate_clevr_dataset_images.py -- \
        --output-folder=$output_folder/$folder --n-batches $concurrent_batches --batch-index $[$batch - 1] --use-gpu &
done
wait

folder=sl

if [[ $regenerate_latents -eq 1 ]]; then
    python generate_dataset_latent.py --output-folder=$output_folder/$folder --n-points=$intervention_samples \
        --position_std=$position_std --hue-spotlight
fi

for (( batch=0 ; batch<$concurrent_batches ; batch++));
do
    $blender --background --python generate_clevr_dataset_images.py -- \
        --output-folder=$output_folder/$folder --n-batches $concurrent_batches --batch-index $[$batch - 1] --use-gpu &
done
wait


folder=bg

if [[ $regenerate_latents -eq 1 ]]; then
    python generate_dataset_latent.py --output-folder=$output_folder/$folder --n-points=$intervention_samples \
        --position_std=$position_std --hue-background
fi

for (( batch=0 ; batch<$concurrent_batches ; batch++));
do
    $blender --background --python generate_clevr_dataset_images.py -- \
        --output-folder=$output_folder/$folder --n-batches $concurrent_batches --batch-index $[$batch - 1] --use-gpu &
done
wait
