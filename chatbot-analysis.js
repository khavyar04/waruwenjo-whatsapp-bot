const fetch = require("node-fetch");
const { API_URL } = require("./config");
const { testConversations } = require("./data/testCases");
const { classifyResponse } = require("./utils/classifier");
const { generateReport } = require("./utils/reporter");

let results = [];

async function sendMessage(sessionId, message) {
    const startTime = Date.now();

    const response = await fetch(API_URL, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            sessionId,
            message,
            visitorName: "Test User",
            visitorEmail: "",
            languageCode: "en"
        })
    });

    const data = await response.json();
    const endTime = Date.now();

    return {
        message,
        reply: data.message,
        responseTime: (endTime - startTime) / 1000
    };
}

async function runAnalysis() {
    console.log("🚀 Running Chatbot Analysis...\n");

    for (let i = 0; i < testConversations.length; i++) {
        const sessionId = "session-" + i;
        const conversation = testConversations[i];

        console.log(`--- Conversation ${i + 1} ---`);

        let steps = 0;

        for (let msg of conversation) {
            const result = await sendMessage(sessionId, msg);
            const type = classifyResponse(result.reply);

            console.log(`User: ${msg}`);
            console.log(`Bot: ${result.reply}`);
            console.log(`⏱ ${result.responseTime}s | Type: ${type}\n`);

            results.push({ ...result, type });
            steps++;
        }

        console.log(`➡️ Steps: ${steps}\n`);
    }

    generateReport(results);
}

runAnalysis();