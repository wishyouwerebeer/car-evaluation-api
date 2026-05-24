# Deployment Guide: Local VM to Cloud Run

This guide provides the exact terminal commands required to set up the environment on a Google Compute Engine VM, train the model, and deploy it to Google Cloud Run.

## 1. Local / Cloud Shell: Create and Access the VM

Run this in your local terminal or Google Cloud Shell to provision the VM with full API scopes:

```bash
# Set your project and region (replace if necessary)
export PROJECT_ID=$(gcloud config get-value project)
export REGION="us-central1"
export ZONE="us-central1-a"

# Create the VM instance
gcloud compute instances create mlops-build-vm \
    --project=$PROJECT_ID \
    --zone=$ZONE \
    --machine-type=e2-medium \
    --network-interface=network-tier=PREMIUM,subnet=default \
    --maintenance-policy=MIGRATE \
    --scopes=[https://www.googleapis.com/auth/cloud-platform](https://www.googleapis.com/auth/cloud-platform) \
    --create-disk=auto-delete=yes,boot=yes,device-name=mlops-build-vm,image=projects/debian-cloud/global/images/family/debian-12,mode=rw,size=50,type=projects/$PROJECT_ID/zones/$ZONE/diskTypes/pd-balanced

# SSH into the newly created VM
gcloud compute ssh mlops-build-vm --zone=$ZONE