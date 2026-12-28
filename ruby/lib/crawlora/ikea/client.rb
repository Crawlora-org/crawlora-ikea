require "json"
require "net/http"
require "uri"

module Crawlora
  module Ikea
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"ikea-availability": {"bodyParam": null, "bodyRequired": false, "id": "ikea-availability", "method": "GET", "params": [{"description": "IKEA item number", "in": "query", "name": "item_no", "required": true, "type": "string", "x-example": "80213074"}, {"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}], "path": "/ikea/availability", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "item_no", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "ikea-categories": {"bodyParam": null, "bodyRequired": false, "id": "ikea-categories", "method": "GET", "params": [{"description": "Case-insensitive substring filter on category name", "in": "query", "name": "q", "type": "string", "x-example": "desk"}, {"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}, {"default": "en", "description": "Lowercase 2-letter IKEA site language code", "in": "query", "name": "language", "type": "string"}, {"default": 1, "description": "1-based page number", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": 100, "description": "Result count per page (1-1000)", "in": "query", "maximum": 1000, "minimum": 1, "name": "page_size", "type": "integer"}], "path": "/ikea/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "ikea-category": {"bodyParam": null, "bodyRequired": false, "id": "ikea-category", "method": "GET", "params": [{"description": "IKEA category key", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "20649"}, {"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}, {"default": "en", "description": "Lowercase 2-letter IKEA site language code", "in": "query", "name": "language", "type": "string"}, {"default": 0, "description": "Zero-based result offset", "in": "query", "maximum": 9999, "minimum": 0, "name": "offset", "type": "integer"}, {"default": 24, "description": "Result count (1-100)", "in": "query", "maximum": 100, "minimum": 1, "name": "size", "type": "integer"}, {"default": "relevance", "description": "Result order", "enum": ["relevance", "price-low", "price-high", "newest", "rating", "name", "popular", "width", "height", "depth", "length"], "in": "query", "name": "sort", "type": "string"}], "path": "/ikea/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "size", "type": "integer"}, {"enum": ["relevance", "price-low", "price-high", "newest", "rating", "name", "popular", "width", "height", "depth", "length"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "ikea-product": {"bodyParam": null, "bodyRequired": false, "id": "ikea-product", "method": "GET", "params": [{"description": "IKEA item number", "in": "query", "name": "item_no", "required": true, "type": "string", "x-example": "80213074"}, {"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}, {"default": "en", "description": "Lowercase 2-letter IKEA site language code", "in": "query", "name": "language", "type": "string"}], "path": "/ikea/product", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "item_no", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "ikea-reviews": {"bodyParam": null, "bodyRequired": false, "id": "ikea-reviews", "method": "GET", "params": [{"description": "IKEA item number", "in": "query", "name": "item_no", "required": true, "type": "string", "x-example": "80213074"}, {"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}, {"default": "en", "description": "Lowercase 2-letter IKEA site language code", "in": "query", "name": "language", "type": "string"}], "path": "/ikea/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "item_no", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "ikea-search": {"bodyParam": null, "bodyRequired": false, "id": "ikea-search", "method": "GET", "params": [{"description": "Free-text product search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "desk"}, {"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}, {"default": "en", "description": "Lowercase 2-letter IKEA site language code", "in": "query", "name": "language", "type": "string"}, {"default": 24, "description": "Result count (1-100)", "in": "query", "maximum": 100, "minimum": 1, "name": "size", "type": "integer"}], "path": "/ikea/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "ikea-store": {"bodyParam": null, "bodyRequired": false, "id": "ikea-store", "method": "GET", "params": [{"description": "IKEA store URL slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "burbank"}, {"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}, {"default": "en", "description": "Lowercase 2-letter IKEA site language code", "in": "query", "name": "language", "type": "string"}], "path": "/ikea/store", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "ikea-stores": {"bodyParam": null, "bodyRequired": false, "id": "ikea-stores", "method": "GET", "params": [{"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}, {"default": "en", "description": "Lowercase 2-letter IKEA site language code", "in": "query", "name": "language", "type": "string"}], "path": "/ikea/stores", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "ikea-suggest": {"bodyParam": null, "bodyRequired": false, "id": "ikea-suggest", "method": "GET", "params": [{"description": "Partial or full search term", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "des"}, {"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}, {"default": "en", "description": "Lowercase 2-letter IKEA site language code", "in": "query", "name": "language", "type": "string"}, {"default": 5, "description": "Top-product count (1-20)", "in": "query", "maximum": 20, "minimum": 1, "name": "size", "type": "integer"}], "path": "/ikea/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "size", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["ikea-availability", "ikea-categories", "ikea-category", "ikea-product", "ikea-reviews", "ikea-search", "ikea-store", "ikea-stores", "ikea-suggest"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-ikea-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('availability') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ikea-availability', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ikea-categories', params, response_type: response_type)
      end
      define_method('category') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ikea-category', params, response_type: response_type)
      end
      define_method('product') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ikea-product', params, response_type: response_type)
      end
      define_method('reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ikea-reviews', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ikea-search', params, response_type: response_type)
      end
      define_method('store') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ikea-store', params, response_type: response_type)
      end
      define_method('stores') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ikea-stores', params, response_type: response_type)
      end
      define_method('suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ikea-suggest', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
