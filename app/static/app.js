// ======================================================
// ELEMENTS
// ======================================================

const imageInput = document.getElementById("imageInput");
const preview = document.getElementById("preview");

const predictBtn = document.getElementById("predictBtn");

const loading = document.getElementById("loading");
const resultArea = document.getElementById("resultArea");

const totalObject = document.getElementById("totalObject");
const detectTime = document.getElementById("time");
const detectionList = document.getElementById("detectionList");

// ======================================================
// PREVIEW IMAGE
// ======================================================

imageInput.addEventListener("change", () => {

    if (!imageInput.files.length) {

        predictBtn.disabled = true;
        return;

    }

    preview.src = URL.createObjectURL(imageInput.files[0]);

    preview.style.display = "block";

    predictBtn.disabled = false;

});

// ======================================================
// PREDICT
// ======================================================

predictBtn.addEventListener("click", async () => {

    if (!imageInput.files.length) {

        alert("Vui lòng chọn ảnh.");

        return;

    }

    const formData = new FormData();

    formData.append(
        "file",
        imageInput.files[0]
    );

    loading.style.display = "block";

    resultArea.style.display = "none";

    predictBtn.disabled = true;

    try {

        const response = await fetch("/api/predict", {

            method: "POST",

            body: formData

        });

        const data = await response.json();

        if (!response.ok) {

            throw new Error(
                data.message || "Prediction failed."
            );

        }

        loading.style.display = "none";

        resultArea.style.display = "block";

        predictBtn.disabled = false;

        // =============================================
        // IMAGE
        // =============================================

        if (data.image) {

            preview.src = data.image;

        }

        // =============================================
        // RESULT
        // =============================================

        totalObject.innerHTML = data.count;

        detectTime.innerHTML = data.time_ms;

        detectionList.innerHTML = "";

        // =============================================
        // NO DETECTION
        // =============================================

        if (data.count === 0) {

            detectionList.innerHTML = `

                <div class="alert alert-warning">

                    Không phát hiện táo.

                </div>

            `;

            return;

        }

        // =============================================
        // DETECTIONS
        // =============================================

        data.detections.forEach((item, index) => {

            detectionList.innerHTML += `
<div class="card mb-3 shadow-sm">
    <div class="card-body">

        <h5 class="text-success fw-bold">
            ${index + 1}. ${item.label}
        </h5>

        <p class="mb-1">
            <strong>Độ chính xác:</strong>
            ${item.confidence}%
        </p>

        <p class="mb-0">
            <strong>Bounding Box:</strong>
            ${
                item.bbox
                    ? `(${item.bbox.join(", ")})`
                    : "Không có dữ liệu"
            }
        </p>

    </div>
</div>
`;

        });

    }

    catch (error) {

        loading.style.display = "none";

        resultArea.style.display = "block";

        predictBtn.disabled = false;

        alert(error.message);

        console.error(error);

    }

});