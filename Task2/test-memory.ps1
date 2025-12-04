# test-memory.ps1
$pod = (minikube kubectl -- get pods -o name | Select-Object -First 1)
Write-Host "Потребляем память в поде: $pod"
minikube kubectl -- exec $pod -- sh -c "dd if=/dev/zero of=/tmp/memory_hog bs=1M count=5 && echo '5MB потреблено' || echo 'Ошибка'"