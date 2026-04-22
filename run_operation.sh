#!/bin/bash

# 运行操作并处理输出
operation=$1
bundle_id=$2
app_id=$3
country=$4
app_ver_id=$5
output_dir="ipaDown"

# 确保输出目录存在
mkdir -p $output_dir

# 运行相应的操作
if [ "$operation" == "lookup" ]; then
    if [ -n "$bundle_id" ]; then
        python3 src/main.py lookup --bundle-id "$bundle_id" --country "$country"
    elif [ -n "$app_id" ]; then
        python3 src/main.py lookup --app-id "$app_id" --country "$country"
    else
        echo "Error: Either bundle_id or app_id must be provided for lookup operation"
        exit 1
    fi

elif [[ "$operation" == historyver* ]]; then
    if [ "$operation" == "historyver" ]; then
        python3 src/main.py historyver --bundle-id "$bundle_id" --country "$country"
    elif [ "$operation" == "historyver_id" ]; then
        python3 src/main.py historyver_id --app-id "$app_id"
    fi

elif [[ "$operation" == download* ]]; then
    if [ "$operation" == "download" ]; then
        output=$(python3 src/main.py download --bundle-id "$bundle_id" --app-ver-id "$app_ver_id" --country "$country" --output-dir "$output_dir")
    elif [ "$operation" == "download_id" ]; then
        output=$(python3 src/main.py download_id --app-id "$app_id" --app-ver-id "$app_ver_id" --output-dir "$output_dir")
    fi
    
    echo "Got Downloading JSON result: $output"
    
    # 提取输出信息
    appName=$(echo "$output" | jq -r '.appName')
    appBundleId=$(echo "$output" | jq -r '.appBundleId')
    appVer=$(echo "$output" | jq -r '.appVer')
    appId=$(echo "$output" | jq -r '.appId')
    appVerId=$(echo "$output" | jq -r '.appVerId')
    
    # 设置输出变量
    echo "::set-output name=needIPARelease::1"
    echo "::set-output name=appName::$appName"
    echo "::set-output name=appBundleId::$appBundleId"
    echo "::set-output name=appVer::$appVer"
    echo "::set-output name=appId::$appId"
    echo "::set-output name=appVerId::$appVerId"

else
    echo "Unknown Operation: $operation"
    exit 1
fi
