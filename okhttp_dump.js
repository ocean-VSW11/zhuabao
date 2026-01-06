Java.perform(function () {

    var RealCall = Java.use("okhttp3.RealCall");

    RealCall.getResponseWithInterceptorChain.implementation = function () {
        var request = this.request();
        
        var url = request.url().toString();
        var method = request.method();
        var headers = request.headers().toString();
        var body = "";

        try {
            var bodyObj = request.body();
            if (bodyObj) {
                var Buffer = Java.use("okio.Buffer");
                var buffer = Buffer.$new();
                bodyObj.writeTo(buffer);
                body = buffer.readUtf8();
            }
        } catch (e) {}

        console.log("\n====== OkHttp Request ======");
        console.log(method + " " + url);
        console.log(headers);
        console.log("Body:", body);

        return this.getResponseWithInterceptorChain();
    };
});
