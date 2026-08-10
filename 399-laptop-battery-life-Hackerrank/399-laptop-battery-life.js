function processData(input) {
    const lines = input.trim().split("\n");

    const str = lines[0];
    const pos = parseInt(lines[1], 10);

    // Convert 1-based position to 0-based index
    const index = pos + 1;

    if (index < 0 || index >= str.length) {
        console.log("Invalid position");
        return;
    }

    const result = str.substring(0, index) + str.substring(index + 1);

    console.log(result);
}

process.stdin.resume();
process.stdin.setEncoding("ascii");

let _input = "";

process.stdin.on("data", function(input) {
    _input += input;
});

process.stdin.on("end", function() {
    processData(_input);
});


// Synced seamlessly with LeetHub Pro
// Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
// Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna