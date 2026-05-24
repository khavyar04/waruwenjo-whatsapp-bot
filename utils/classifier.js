exports.classifyResponse = (reply) => {
    if (!reply) return "fallback";

    if (reply.length < 80) return "static";

    if (reply.includes("error") || reply.includes("I apologize"))
        return "fallback";

    return "dynamic";
};