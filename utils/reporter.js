const fs = require("fs");

exports.generateReport = (results) => {
    console.log("\n📊 FINAL REPORT\n");

    const avgTime =
        results.reduce((sum, r) => sum + r.responseTime, 0) / results.length;

    const staticCount = results.filter(r => r.type === "static").length;
    const dynamicCount = results.filter(r => r.type === "dynamic").length;
    const fallbackCount = results.filter(r => r.type === "fallback").length;

    console.log(`Avg Response Time: ${avgTime.toFixed(2)}s`);
    console.log(`Static: ${staticCount}`);
    console.log(`Dynamic: ${dynamicCount}`);
    console.log(`Fallback: ${fallbackCount}`);

    fs.writeFileSync("./data/results.json", JSON.stringify(results, null, 2));

    console.log("\n✅ Results saved to data/results.json");
};